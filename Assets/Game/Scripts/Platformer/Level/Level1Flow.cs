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
    /// 关卡 1 的开场和出口。草地、地面、平台和悬空的人都是场景里的物体。
    /// 靠近出口 2.5 米触发。平台顶面在 y = 1.2。这些是临时数。
    /// </summary>
    [DefaultExecutionOrder(50)]
    public class Level1Flow : MonoBehaviour
    {
        const float ExitNoticeDistance = 2.5f;

        Transform player;
        ThirdPersonCamera orbit;
        Camera eyes;
        Transform exit;
        bool exitReady;
        bool landable;
        bool choosing;
        bool entered;
        bool watchMove;
        float movedTime;
        Vector3 movedFrom;
        GameObject tabPrompt;
        GameObject movePrompt;
        Graphic[] moveLabels;
        GameObject blueR;
        Transform level;
        Transform oddGrass;
        Transform[] squares;
        Transform[] solids;
        int anchorX = -1;
        int anchorZ = -1;
        float side;
        float squareY;
        float solidY;
        float exitBaseY;
        float oddBaseY;
        float exitLift;

        float starOriginZ;

        void Start()
        {
            player = GameObject.FindGameObjectWithTag("Player").transform;
            eyes = Camera.main;
            orbit = eyes.GetComponent<ThirdPersonCamera>();
            orbit.enabled = false;
            BreathBody.PauseSuffocation = true;
            KeyBindingManager.Cutscene = true;

            exit = GameObject.Find("Exit").transform;
            starOriginZ = player.position.z;
            BindField();
            StartCoroutine(FallOntoGrass());
        }

        void Update()
        {
            RenderSettings.skybox.SetFloat("_StarFlow", (player.position.z - starOriginZ) * 0.1f);
            if (Input.GetKeyDown(KeyCode.Tab) && tabPrompt != null && tabPrompt.activeSelf)
            {
                tabPrompt.SetActive(false);
                if (DialogueUIController.Instance.IsOpen)
                    DialogueUIController.Instance.Close();
                KeyRemapMenuController.Instance.OpenMenu();
                StartCoroutine(AfterKeyboard());
            }

            if (watchMove)
            {
                Vector3 now = Flat(player.position);
                float speed = Vector3.Distance(now, movedFrom) / Time.deltaTime;
                movedFrom = now;
                if (speed > 0.5f) movedTime += Time.deltaTime;
                if (movedTime >= 5f)
                {
                    watchMove = false;
                    movePrompt.SetActive(false);
                    Say("Find the exit. Don't go in.", null);
                }
            }

            FollowGrass();
            if (!exitReady && Vector3.Distance(Flat(player.position), Flat(exit.position)) < ExitNoticeDistance)
            {
                exitReady = true;
                StartCoroutine(RaiseExit());
            }

            if (choosing && blueR != null && blueR.activeSelf && Input.GetKeyDown(KeyCode.R))
            {
                choosing = false;
                blueR.SetActive(false);
                if (DreamMemory.Level1ObeyedCount == 0)
                {
                    DreamMemory.CountLevel1Obeyed();
                    DreamPortal.Load("Level0");
                }
                else DreamPortal.Load("Level2");
            }
        }

        IEnumerator FallOntoGrass()
        {
            StarterAssets.ThirdPersonController body = player.GetComponent<StarterAssets.ThirdPersonController>();
            float settled = 0f;
            while (settled < 0.35f)
            {
                if (body.Grounded) settled += Time.deltaTime;
                else settled = 0f;
                yield return null;
            }

            KeyBindingManager.Cutscene = false;
            orbit.enabled = true;
            BreathBody.PauseSuffocation = false;
            Say("……", () => StartCoroutine(Bandage()));
        }

        void OnDestroy()
        {
            KeyBindingManager.Cutscene = false;
            BreathBody.PauseSuffocation = false;
        }

        IEnumerator Bandage()
        {
            yield return new WaitForSeconds(1f);
            tabPrompt = BottomPrompt("Tab", new Color(0.85f, 0.12f, 0.1f), new Vector2(0f, 210f));
            Say("Bandage it, quick.", null);
        }

        IEnumerator AfterKeyboard()
        {
            while (KeyRemapMenuController.Instance.IsOpen) yield return null;
            Say(new[] { "That's better.", "I've been waiting a long time.", "...", "Move around a little." }, ShowMoveHints);
        }

        void ShowMoveHints()
        {
            movePrompt = new GameObject("MoveHints", typeof(RectTransform));
            movePrompt.transform.SetParent(FindObjectOfType<Canvas>().transform, false);
            RectTransform row = movePrompt.GetComponent<RectTransform>();
            row.anchorMin = row.anchorMax = new Vector2(0.5f, 0.5f);
            row.sizeDelta = new Vector2(760f, 90f);
            moveLabels = new Graphic[5];
            string[] letters = { "W", "A", "S", "D", "space" };
            for (int i = 0; i < letters.Length; i++)
            {
                GameObject chip = new GameObject(letters[i], typeof(RectTransform), typeof(Image));
                chip.transform.SetParent(movePrompt.transform, false);
                RectTransform rect = chip.GetComponent<RectTransform>();
                rect.anchorMin = rect.anchorMax = new Vector2(0.5f, 0.5f);
                bool space = letters[i] == "space";
                rect.sizeDelta = space ? new Vector2(240f, 96f) : new Vector2(96f, 72f);
                rect.anchoredPosition = new Vector2(space ? 270f : -280f + i * 120f, 0f);
                chip.GetComponent<Image>().color = Color.white;
                chip.GetComponent<Image>().raycastTarget = false;
                Text typed = Printed(chip.transform, space ? "Space" : letters[i], 36);
                moveLabels[i] = typed;
            }
            Say("Tch.", TurnMoveHintsBlue);
        }

        void TurnMoveHintsBlue()
        {
            for (int i = 0; i < moveLabels.Length; i++)
                moveLabels[i].color = new Color(0.25f, 0.45f, 0.95f);
            movedFrom = Flat(player.position);
            movedTime = 0f;
            watchMove = true;
        }

        void BindField()
        {
            level = GameObject.Find("Level1").transform;
            oddGrass = GameObject.Find("OddGrass").transform;
            squares = new[]
            {
                GameObject.Find("Field").transform,
                GameObject.Find("Field_1").transform,
                GameObject.Find("Field_2").transform,
                GameObject.Find("Field_3").transform,
            };
            solids = new[]
            {
                GameObject.Find("FieldSolid").transform,
                GameObject.Find("FieldSolid_1").transform,
                GameObject.Find("FieldSolid_2").transform,
                GameObject.Find("FieldSolid_3").transform,
            };
            side = squares[0].localScale.x;
            squareY = squares[0].localPosition.y;
            solidY = solids[0].localPosition.y;
            exitBaseY = exit.localPosition.y;
            oddBaseY = oddGrass.localPosition.y;
            PlaceSquares();
            PinPortal();
        }

        void PlaceSquares()
        {
            int index = 0;
            for (int dz = 0; dz < 2; dz++)
            {
                for (int dx = 0; dx < 2; dx++)
                {
                    float x = (anchorX + dx + 0.5f) * side;
                    float z = (anchorZ + dz + 0.5f) * side;
                    Vector3 grassPos = squares[index].localPosition;
                    grassPos.x = x;
                    grassPos.y = squareY;
                    grassPos.z = z;
                    squares[index].localPosition = grassPos;
                    Vector3 groundPos = solids[index].localPosition;
                    groundPos.x = x;
                    groundPos.y = solidY;
                    groundPos.z = z;
                    solids[index].localPosition = groundPos;
                    index++;
                }
            }
        }

        void FollowGrass()
        {
            if (!orbit.enabled) return;
            const float lead = 32f;
            Vector3 local = level.InverseTransformPoint(player.position);
            float minX = anchorX * side;
            float maxX = (anchorX + 2) * side;
            float minZ = anchorZ * side;
            float maxZ = (anchorZ + 2) * side;
            int nextX = anchorX;
            int nextZ = anchorZ;
            if (local.x - minX < lead) nextX = anchorX - 1;
            else if (maxX - local.x < lead) nextX = anchorX + 1;
            if (local.z - minZ < lead) nextZ = anchorZ - 1;
            else if (maxZ - local.z < lead) nextZ = anchorZ + 1;
            if (nextX == anchorX && nextZ == anchorZ) return;
            anchorX = nextX;
            anchorZ = nextZ;
            PlaceSquares();
            PinPortal();
        }

        void PinPortal()
        {
            float x = (anchorX + 1f) * side;
            float z = (anchorZ + 1f) * side;
            Vector3 exitPos = exit.localPosition;
            exitPos.x = x;
            exitPos.y = exitBaseY + exitLift;
            exitPos.z = z;
            exit.localPosition = exitPos;
            KinematicMover mover = exit.GetComponent<KinematicMover>();
            if (mover != null) mover.Pose(exit.position, exit.rotation);
            Vector3 oddPos = oddGrass.localPosition;
            oddPos.x = x;
            oddPos.y = oddBaseY;
            oddPos.z = z;
            oddGrass.localPosition = oddPos;
        }

        IEnumerator RaiseExit()
        {
            Say("Stop.", null);
            float time = 0f;
            while (time < 1.4f)
            {
                time += Time.deltaTime;
                exitLift = Mathf.SmoothStep(0f, 2.2f, time / 1.4f);
                PinPortal();
                yield return null;
            }
            exitLift = 2.2f;
            PinPortal();
            Collider slab = exit.GetComponent<Collider>();
            Collider body = player.GetComponent<Collider>();
            while (slab.bounds.Intersects(body.bounds)) yield return null;
            slab.isTrigger = false;
            landable = true;
            if (entered) yield break;
            Say("Don't go in.", ShowBlueR);
        }

        void ShowBlueR()
        {
            blueR = BottomPrompt("R", new Color(0.25f, 0.45f, 0.95f), new Vector2(0f, 210f));
            choosing = true;
        }

        void FixedUpdate()
        {
            if (!landable) return;
            Collider slab = exit.GetComponent<Collider>();
            Collider body = player.GetComponent<Collider>();
            if (entered || !StandingOn(body, slab)) return;
            entered = true;
            exitReady = false;
            choosing = false;
            if (blueR != null) blueR.SetActive(false);
            Say("Damn.", () => DreamPortal.Load("Level4"));
        }

        void Say(string line, System.Action then)
        {
            DialogueUIController.Instance.Open(new[] { line }, this, then);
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

        static void Pose(Transform block, Vector3 position, Quaternion rotation)
        {
            Platformer.Player.KinematicMover mover = block.GetComponent<Platformer.Player.KinematicMover>();
            if (mover == null) mover = block.gameObject.AddComponent<Platformer.Player.KinematicMover>();
            mover.Pose(position, rotation);
        }

        static bool StandingOn(Collider body, Collider slab)
        {
            Bounds platform = slab.bounds;
            Bounds person = body.bounds;
            bool over = person.min.x < platform.max.x && person.max.x > platform.min.x
                && person.min.z < platform.max.z && person.max.z > platform.min.z;
            float feet = person.min.y;
            return over && feet >= platform.max.y - 0.25f && feet <= platform.max.y + 0.45f;
        }

        static Vector3 Flat(Vector3 value) => new Vector3(value.x, 0f, value.z);
    }
}
