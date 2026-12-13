using System.Collections;
using Platformer.Dialogue;
using Platformer.KeyBinding;
using Platformer.Player;
using Platformer.UI;
using UnityEngine;
using UnityEngine.UI;

namespace Platformer.Level
{
    /// <summary>
    /// 关卡 2。八块立方体是场景里的物体，代码只做散开、转圈、拼回和进出关。
    /// 临时数：每块 8 米。环半径 16 米，整圈每秒转 12 度。每块自己也绕竖直轴转，每秒 45 度，脚下那块一样。
    /// 开场大方块先自转 2 秒。散开的 2.5 秒里转不停。上层沿原方向外移，下层先在低处绕进空档再升起。
    /// 拼回去的块回到原中心并继续自转。
    /// 俯视看到散开，再看环转 3 秒，然后切回跟随玩家的第三人称。
    /// </summary>
    [DefaultExecutionOrder(50)]
    public class Level2Flow : MonoBehaviour
    {
        const float Radius = 16f;
        const float SpinSpeed = 12f;
        const float SelfSpin = 45f;
        const float IntroTime = 2f;
        const float SplitTime = 2.5f;
        const float SlidePortion = 0.6f;
        const float RiseStart = 0.55f;
        const float WatchSpin = 3f;
        const float ReturnTime = 1.2f;

        static readonly string[] Names =
        {
            "CubeStay",
            "CubeLeftRightA", "CubeLeftRightB",
            "CubeUpDownA", "CubeUpDownB",
            "CubeDiagonalA", "CubeDiagonalB",
            "CubeRandom",
        };

        Transform player;
        ThirdPersonCamera orbit;
        Piece[] pieces;
        GameObject tabPrompt;
        Piece riding;
        Vector3 riddenFrom;
        Vector3 hub;
        float assemblySpin;
        float turn;
        float watched;
        float introTime;
        bool introDone;
        bool splitting;
        bool scattered;
        bool following;
        bool assembled;
        bool entered;

        void Start()
        {
            player = GameObject.FindGameObjectWithTag("Player").transform;
            orbit = Camera.main.GetComponent<ThirdPersonCamera>();
            orbit.enabled = false;
            KeyBindingManager.Instance.StandOnBreath();
            pieces = new Piece[Names.Length];
            for (int i = 0; i < Names.Length; i++)
            {
                Transform body = GameObject.Find(Names[i]).transform;
                Piece piece = new Piece();
                piece.body = body;
                piece.solid = body.GetComponent<Collider>();
                piece.home = body.position;
                piece.line = HintText.Level2Piece[i];
                pieces[i] = piece;
            }

            Mesh[] bricks = Resources.LoadAll<Mesh>("Level2/LegoBrick");
            Mesh brick = null;
            for (int i = 0; i < bricks.Length; i++)
            {
                if (bricks[i].name != "LegoBrick") continue;
                brick = bricks[i];
                break;
            }
            if (brick == null && bricks.Length > 0) brick = bricks[0];
            if (brick != null)
            {
                for (int i = 0; i < pieces.Length; i++)
                {
                    MeshFilter filter = pieces[i].body.GetComponent<MeshFilter>();
                    filter.sharedMesh = brick;
                    Renderer ink = pieces[i].body.GetComponent<Renderer>();
                    ink.material.SetFloat("_Smoothness", 0.62f);
                    ink.material.SetFloat("_Metallic", 0f);
                }
            }

            Vector3 root = pieces[0].body.parent.position;
            hub = new Vector3(root.x, pieces[0].home.y, root.z);
            riding = pieces[0];
            riddenFrom = pieces[0].body.position;
            KeyBindingManager.Cutscene = true;
        }

        void OnDestroy()
        {
            KeyBindingManager.Cutscene = false;
        }

        void Update()
        {
            if (tabPrompt != null && tabPrompt.activeSelf && Input.GetKeyDown(KeyCode.Tab))
                BeginLesson();

            assemblySpin += SpinSpeed * Time.deltaTime;
            if (!introDone)
            {
                introTime += Time.deltaTime;
                PlaceAssembly(true);
                if (introTime < IntroTime) return;
                introDone = true;
                splitting = true;
                StartCoroutine(Split());
                return;
            }

            if (!splitting) PlaceAssembly(false);
            if (!scattered || entered) return;

            SpinRing();

            if (assembled && TouchingYellow())
            {
                Leave("Level4");
                return;
            }

            if (!Input.GetKeyDown(KeyCode.R)) return;

            if (assembled)
            {
                if (OnTop(pieces[0])) Leave("Level3");
                return;
            }

            if (DialogueUIController.Instance.IsOpen) return;
            Piece under = StandingOn();
            if (under == null || under.homeAgain || under.busy) return;
            if (under == pieces[0])
            {
                if (assembled || under.line == null) return;
                under.busy = true;
                Say(new[] { under.line }, () => under.busy = false);
                return;
            }
            under.busy = true;
            under.loose = false;
            Say(new[] { under.line }, () => StartCoroutine(Return(under)));
        }

        void FixedUpdate()
        {
            Rigidbody body = player.GetComponent<StarterAssets.ThirdPersonController>().Body;
            if (body.isKinematic) return;
            if (body.velocity.y > 0.1f)
            {
                riding = null;
                return;
            }

            Piece under = StandingOn();
            if (under != null && under != riding)
            {
                riding = under;
                riddenFrom = PlatformPoint(under);
                return;
            }
            if (under == null && !KeyBindingManager.Cutscene) riding = null;
            if (riding == null) return;

            Vector3 now = PlatformPoint(riding);
            Vector3 delta = now - riddenFrom;
            riddenFrom = now;
            if (delta.sqrMagnitude > 0f) body.MovePosition(body.position + delta);
        }

        static Vector3 PlatformPoint(Piece piece)
        {
            KinematicMover mover = piece.body.GetComponent<KinematicMover>();
            return mover != null ? mover.Goal : piece.body.position;
        }

        IEnumerator Split()
        {
            float[] fromAngle = new float[pieces.Length];
            float[] fromRadius = new float[pieces.Length];
            float[] fromHeight = new float[pieces.Length];
            for (int i = 0; i < pieces.Length; i++)
            {
                Vector3 flat = pieces[i].body.position - hub;
                fromHeight[i] = pieces[i].body.position.y;
                fromRadius[i] = new Vector2(flat.x, flat.z).magnitude;
                fromAngle[i] = Mathf.DeltaAngle(0f, YawOf(pieces[i].body.position) - assemblySpin);
            }

            float time = 0f;
            while (time < SplitTime)
            {
                time += Time.deltaTime;
                float raw = Mathf.Clamp01(time / SplitTime);
                Quaternion facing = Quaternion.Euler(0f, assemblySpin, 0f);
                for (int i = 0; i < pieces.Length; i++)
                    Pose(pieces[i], SpreadPoint(i, fromAngle[i], fromRadius[i], fromHeight[i], raw), facing);
                yield return null;
            }

            for (int i = 0; i < pieces.Length; i++)
            {
                bool upper = Mathf.Abs(fromHeight[i] - hub.y) < 1f;
                pieces[i].slot = upper ? fromAngle[i] : fromAngle[i] + 45f;
                Pose(pieces[i], OnCircle(pieces[i].slot + assemblySpin, Radius, hub.y), Quaternion.Euler(0f, assemblySpin, 0f));
                pieces[i].loose = true;
            }
            splitting = false;
            scattered = true;
        }

        Vector3 SpreadPoint(int index, float fromAngle, float fromRadius, float fromHeight, float raw)
        {
            bool upper = Mathf.Abs(fromHeight - hub.y) < 1f;
            float yaw;
            float radius;
            float height;
            if (upper)
            {
                float outward = Mathf.SmoothStep(0f, 1f, raw);
                yaw = fromAngle + assemblySpin;
                radius = Mathf.Lerp(fromRadius, Radius, outward);
                height = fromHeight;
            }
            else
            {
                float slide = Mathf.SmoothStep(0f, 1f, Mathf.Clamp01(raw / SlidePortion));
                float rise = Mathf.SmoothStep(0f, 1f, Mathf.Clamp01((raw - RiseStart) / (1f - RiseStart)));
                yaw = Mathf.LerpAngle(fromAngle, fromAngle + 45f, slide) + assemblySpin;
                radius = Mathf.Lerp(fromRadius, Radius, slide);
                height = Mathf.Lerp(fromHeight, hub.y, rise);
            }
            return OnCircle(yaw, radius, height);
        }

        void PlaceAssembly(bool all)
        {
            Quaternion facing = Quaternion.Euler(0f, assemblySpin, 0f);
            for (int i = 0; i < pieces.Length; i++)
            {
                if (pieces[i].busy) continue;
                if (!all && !pieces[i].homeAgain) continue;
                Pose(pieces[i], AssemblyPoint(pieces[i]), facing);
            }
        }

        Vector3 AssemblyPoint(Piece piece)
        {
            return hub + Quaternion.Euler(0f, assemblySpin, 0f) * (piece.home - hub);
        }

        void SpinRing()
        {
            turn += SelfSpin * Time.deltaTime;
            Quaternion facing = Quaternion.Euler(0f, assemblySpin + turn, 0f);
            for (int i = 0; i < pieces.Length; i++)
            {
                if (!pieces[i].loose) continue;
                Pose(pieces[i], OnCircle(pieces[i].slot + assemblySpin, Radius, hub.y), facing);
            }
            if (following) return;
            watched += Time.deltaTime;
            if (watched < WatchSpin) return;
            following = true;
            orbit.enabled = true;
            KeyBindingManager.Cutscene = false;
            Say(HintText.Level2Open, ShowTab);
        }

        Vector3 OnCircle(float yaw, float radius, float height)
        {
            Vector3 flat = Quaternion.Euler(0f, yaw, 0f) * Vector3.right * radius;
            return new Vector3(hub.x + flat.x, height, hub.z + flat.z);
        }

        float YawOf(Vector3 world)
        {
            Vector3 flat = world - hub;
            return Mathf.Atan2(-flat.z, flat.x) * Mathf.Rad2Deg;
        }

        IEnumerator Return(Piece piece)
        {
            Vector3 from = piece.body.position;
            Quaternion fromFacing = piece.body.rotation;
            float time = 0f;
            while (time < ReturnTime)
            {
                time += Time.deltaTime;
                float u = Mathf.SmoothStep(0f, 1f, Mathf.Clamp01(time / ReturnTime));
                Pose(piece, Vector3.Lerp(from, AssemblyPoint(piece), u),
                    Quaternion.Slerp(fromFacing, Quaternion.Euler(0f, assemblySpin, 0f), u));
                yield return null;
            }
            Pose(piece, AssemblyPoint(piece), Quaternion.Euler(0f, assemblySpin, 0f));
            Unstick(piece);
            piece.homeAgain = true;
            piece.busy = false;
            if (piece == pieces[0])
            {
                Finish();
                yield break;
            }
            if (!OthersHome() || pieces[0].homeAgain || pieces[0].busy) yield break;
            pieces[0].busy = true;
            pieces[0].loose = false;
            StartCoroutine(Return(pieces[0]));
        }

        void Finish()
        {
            assembled = true;
            PaintYellow();
            if (TouchingYellow())
            {
                Leave("Level4");
                return;
            }
            Say(new[] { HintText.Level2Ready }, null);
        }

        void PaintYellow()
        {
            Material ink = new Material(pieces[0].body.GetComponent<Renderer>().sharedMaterial);
            Color yellow = new Color(0.93f, 0.76f, 0.12f);
            ink.SetColor("_BaseColor", yellow);
            ink.SetColor("_Color", yellow);
            float top = pieces[0].home.y;
            for (int i = 1; i < pieces.Length; i++)
            {
                if (Mathf.Abs(pieces[i].home.y - top) > 0.2f) continue;
                pieces[i].yellow = true;
                pieces[i].body.GetComponent<Renderer>().sharedMaterial = ink;
            }
        }

        void Unstick(Piece piece)
        {
            Vector3 chest = player.position + Vector3.up * 0.9f;
            bool inside = false;
            for (int i = 0; i < pieces.Length; i++)
            {
                if (pieces[i].solid.bounds.Contains(chest)) inside = true;
            }
            if (!inside) return;
            Vector3 seat = piece.body.position;
            float half = piece.body.lossyScale.y * 0.5f;
            Rigidbody body = player.GetComponent<StarterAssets.ThirdPersonController>().Body;
            body.position = new Vector3(seat.x, seat.y + half + 0.05f, seat.z);
            body.velocity = new Vector3(0f, body.velocity.y, 0f);
        }

        bool OthersHome()
        {
            for (int i = 1; i < pieces.Length; i++)
            {
                if (!pieces[i].homeAgain) return false;
            }
            return true;
        }

        bool TouchingYellow()
        {
            Bounds person = player.GetComponent<Collider>().bounds;
            for (int i = 0; i < pieces.Length; i++)
            {
                if (pieces[i].yellow && pieces[i].solid.bounds.Intersects(person)) return true;
            }
            return false;
        }

        Piece StandingOn()
        {
            Collider body = player.GetComponent<Collider>();
            Piece best = null;
            float bestGap = 999f;
            for (int i = 0; i < pieces.Length; i++)
            {
                if (!OnTop(pieces[i])) continue;
                float gap = Mathf.Abs(body.bounds.min.y - pieces[i].solid.bounds.max.y);
                if (gap >= bestGap) continue;
                bestGap = gap;
                best = pieces[i];
            }
            return best;
        }

        static void Pose(Piece piece, Vector3 position, Quaternion rotation)
        {
            KinematicMover mover = piece.body.GetComponent<KinematicMover>();
            if (mover == null) mover = piece.body.gameObject.AddComponent<KinematicMover>();
            mover.Pose(position, rotation);
        }

        bool OnTop(Piece piece)
        {
            Collider body = player.GetComponent<Collider>();
            Bounds platform = piece.solid.bounds;
            Bounds person = body.bounds;
            bool over = person.min.x < platform.max.x && person.max.x > platform.min.x
                && person.min.z < platform.max.z && person.max.z > platform.min.z;
            float feet = person.min.y;
            return over && feet >= platform.max.y - 0.25f && feet <= platform.max.y + 0.45f;
        }

        void BeginLesson()
        {
            tabPrompt.SetActive(false);
            if (DialogueUIController.Instance.IsOpen)
                DialogueUIController.Instance.Close();
            KeyRemapMenuController.Instance.OpenMenu();
            Say(HintText.Level2Teach, null);
        }

        void ShowTab()
        {
            tabPrompt = BottomPrompt("Tab", new Color(0.85f, 0.12f, 0.1f), new Vector2(0f, 210f));
        }

        void Leave(string scene)
        {
            entered = true;
            if (DialogueUIController.Instance.IsOpen)
                DialogueUIController.Instance.Close();
            DreamPortal.Load(scene);
        }

        void Say(string[] lines, System.Action then)
        {
            DialogueUIController.Instance.Open(lines, this, then);
        }

        GameObject BottomPrompt(string text, Color color, Vector2 position)
        {
            GameObject box = new GameObject(text, typeof(RectTransform));
            box.transform.SetParent(FindObjectOfType<Canvas>().transform, false);
            RectTransform rect = box.GetComponent<RectTransform>();
            rect.anchorMin = rect.anchorMax = new Vector2(0.5f, 0f);
            rect.pivot = new Vector2(0.5f, 0f);
            rect.anchoredPosition = position;
            rect.sizeDelta = text == "Tab" ? new Vector2(280f, 120f) : new Vector2(280f, 90f);
            Image background = box.AddComponent<Image>();
            background.color = Color.white;
            background.raycastTarget = false;
            Printed(box.transform, text, 42);
            return box;
        }

        static Text Printed(Transform parent, string text, int size)
        {
            Text label = new GameObject("Label", typeof(RectTransform)).AddComponent<Text>();
            label.transform.SetParent(parent, false);
            RectTransform rect = label.rectTransform;
            rect.anchorMin = Vector2.zero;
            rect.anchorMax = Vector2.one;
            rect.offsetMin = new Vector2(8f, 4f);
            rect.offsetMax = new Vector2(-8f, -4f);
            label.font = DialogueUIController.PrintFont();
            label.fontSize = size;
            label.alignment = TextAnchor.MiddleCenter;
            label.color = new Color(0.08f, 0.08f, 0.1f);
            label.horizontalOverflow = HorizontalWrapMode.Wrap;
            label.raycastTarget = false;
            label.text = text;
            return label;
        }

        sealed class Piece
        {
            public Transform body;
            public Collider solid;
            public Vector3 home;
            public float slot;
            public bool loose;
            public bool homeAgain;
            public bool busy;
            public bool yellow;
            public string line;
        }
    }
}
