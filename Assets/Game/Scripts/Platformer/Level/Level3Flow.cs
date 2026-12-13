using System.Collections.Generic;
using Platformer.Core;
using Platformer.Dialogue;
using Platformer.KeyBinding;
using Platformer.Player;
using StarterAssets;
using UnityEngine;
using UnityEngine.UI;

namespace Platformer.Level
{
    /// <summary>
    /// 关卡 3。俯视迷宫，字母键对应房间。跳跃所在的字母键决定出口，改绑就会把出口搬走。
    /// 人换一间、小方块换一颗键，各算一步。40 步用完，或在错误的房间按下跳跃，都回到关卡 0。
    /// </summary>
    [DefaultExecutionOrder(50)]
    public class Level3Flow : MonoBehaviour
    {
        const int StepBudget = 40;
        const float SlideSpeed = 14f;

        static readonly KeyCode[] Letters =
        {
            KeyCode.Q, KeyCode.W, KeyCode.E, KeyCode.R, KeyCode.T, KeyCode.Y, KeyCode.U, KeyCode.I, KeyCode.O, KeyCode.P,
            KeyCode.A, KeyCode.S, KeyCode.D, KeyCode.F, KeyCode.G, KeyCode.H, KeyCode.J, KeyCode.K, KeyCode.L,
            KeyCode.Z, KeyCode.X, KeyCode.C, KeyCode.V, KeyCode.B, KeyCode.N, KeyCode.M,
        };

        Transform player;
        ThirdPersonController control;
        BreathBody breath;
        KeyBindingManager brain;
        Transform cameraTransform;
        Vector3 savedPos;
        Quaternion savedRot;
        GameObject[] floors;
        Renderer[] ceilings;
        Renderer[] skins;
        readonly Dictionary<KeyCode, int> roomOf = new Dictionary<KeyCode, int>();
        Vector3 mazeOrigin;
        float cell;
        Transform spaceRoom;
        int spaceAt = -1;
        GameObject stepLabel;
        Text stepText;
        GameObject eyesPrompt;
        GameObject readyPrompt;
        KeyCode lastSquare;
        KeyCode portalHost;
        int portalCell = -1;
        Material floorA;
        Material floorB;
        Vector3 slideDir;
        int current = -1;
        int steps = StepBudget;
        float lookYaw;
        float lookPitch;
        bool counting;
        bool seenMaze;
        bool sliding;
        bool floorOpen;
        bool manualEyes;
        bool eyesWereOn;
        bool ended;

        void Awake()
        {
            player = GameObject.FindGameObjectWithTag("Player").transform;
            control = player.GetComponent<ThirdPersonController>();
            breath = player.GetComponent<BreathBody>();
            brain = KeyBindingManager.Instance;
            skins = player.GetComponentsInChildren<SkinnedMeshRenderer>();
            cameraTransform = Camera.main.transform;
            cameraTransform.GetComponent<ThirdPersonCamera>().enabled = false;
            savedPos = cameraTransform.position;
            savedRot = cameraTransform.rotation;
            BreathBody.PauseSuffocation = true;
            KeyBindingManager.Cutscene = true;
            BindMaze();
            Deal();
            PlaceSpace();
        }

        void Start()
        {
            Say(HintText.Level3BeforeJump, ShowJump);
        }

        void ShowJump()
        {
            Rigidbody body = control.Body;
            Vector3 velocity = body.velocity;
            velocity.y = Mathf.Sqrt(control.JumpHeight * 2f * Mathf.Abs(control.Gravity));
            body.velocity = velocity;
            Say(new[] { HintText.Level3Jump }, AfterJump);
        }

        void AfterJump()
        {
            Say(HintText.Level3AfterJump, BeginPlay);
        }

        void BeginPlay()
        {
            KeyBindingManager.Cutscene = false;
            counting = true;
            lastSquare = brain.Square;
            ShowSteps();
        }

        void Update()
        {
            if (ended) return;
            WorldMusic.Inner = EyesOn();
            if (!floorOpen) PlaceSpace();
            KeyCode now = brain.Square;
            if (counting && now != lastSquare)
            {
                Spend();
                if (!ended) StepWithSquare(brain.SquareStep);
            }
            lastSquare = now;
            NoteJumpHost();
            if (ended) return;
            if (brain.EyesTapped)
            {
                manualEyes = !manualEyes;
                if (eyesPrompt != null) eyesPrompt.SetActive(false);
            }
            TrackRoom();
            KeyBindingManager.RoomBlink = BlinkHere();
            if (counting && current >= 0 && brain.JumpTapped && !floorOpen) TryJump();
            if (!floorOpen || player.position.y >= -0.5f) return;
            if (readyPrompt == null) readyPrompt = Bottom(HintText.Level3Ready, new Vector2(0f, 80f));
            if (Input.GetKeyDown(KeyCode.R)) DreamPortal.Load("Level4");
        }

        void FixedUpdate()
        {
            if (!sliding || ended) return;
            Vector3 origin = player.position + Vector3.up * 0.9f;
            RaycastHit[] hits = Physics.RaycastAll(origin, slideDir, 0.55f, ~0, QueryTriggerInteraction.Ignore);
            foreach (RaycastHit hit in hits)
            {
                if (hit.transform == player || hit.transform.IsChildOf(player)) continue;
                sliding = false;
                return;
            }
            Rigidbody body = control.Body;
            body.velocity = slideDir * SlideSpeed;
        }

        void LateUpdate()
        {
            bool eyes = EyesOn();
            foreach (Renderer ceiling in ceilings) ceiling.enabled = false;
            foreach (Renderer skin in skins) skin.enabled = !eyes;
            if (eyes)
            {
                eyesWereOn = true;
                if (!GameplayInputGate.IsLocked)
                {
                    lookYaw += Input.GetAxis("Mouse X") * 2f;
                    lookPitch -= Input.GetAxis("Mouse Y") * 2f;
                    lookPitch = Mathf.Clamp(lookPitch, -50f, 70f);
                }
                Vector3 eye = player.position + Vector3.up * 1.55f;
                cameraTransform.SetPositionAndRotation(eye, Quaternion.Euler(lookPitch, lookYaw, 0f));
                Cursor.lockState = GameplayInputGate.IsLocked ? CursorLockMode.None : CursorLockMode.Locked;
                Cursor.visible = GameplayInputGate.IsLocked;
            }
            else if (eyesWereOn)
            {
                eyesWereOn = false;
                cameraTransform.SetPositionAndRotation(savedPos, savedRot);
            }
            if (stepLabel != null) stepLabel.transform.SetAsLastSibling();
        }

        void TrackRoom()
        {
            int cell = CellAt(player.position);
            if (cell < 0)
            {
                current = -1;
                return;
            }
            if (!seenMaze)
            {
                seenMaze = true;
                current = cell;
                ShiftPortal();
                Say(HintText.Level3Inside, ShowEyesPrompt);
                Trigger(cell);
                return;
            }
            if (cell == current) return;
            current = cell;
            ShiftPortal();
            if (counting) Spend();
            if (ended || sliding) return;
            Trigger(cell);
        }

        void Trigger(int room)
        {
            KeyCode key = brain.Square;
            if (brain.IsDead(key)) return;
            if (!roomOf.TryGetValue(key, out int mapped) || mapped != room) return;
            KeyBindingManager.Verb verb = brain.VerbOn(key);
            if (verb == KeyBindingManager.Verb.Move) StartSlide(brain.AxisOn(key));
            else if (verb == KeyBindingManager.Verb.Breath) breath.PlayGasp();
        }

        void StartSlide(Vector2 axis)
        {
            if (axis.sqrMagnitude < 0.01f) return;
            slideDir = Quaternion.Euler(0f, ThirdPersonCamera.FacingYaw(), 0f) * new Vector3(axis.x, 0f, axis.y);
            slideDir.y = 0f;
            if (slideDir.sqrMagnitude < 0.01f) return;
            slideDir.Normalize();
            sliding = true;
        }

        bool BlinkHere()
        {
            if (current < 0) return false;
            KeyCode key = brain.Square;
            if (brain.IsDead(key) || brain.VerbOn(key) != KeyBindingManager.Verb.Blink) return false;
            return roomOf.TryGetValue(key, out int room) && room == current;
        }

        bool EyesOn()
        {
            if (manualEyes) return true;
            if (current < 0 || floorOpen) return false;
            KeyCode key = brain.Square;
            if (brain.IsDead(key) || brain.VerbOn(key) != KeyBindingManager.Verb.Eyes) return false;
            return roomOf.TryGetValue(key, out int room) && room == current;
        }

        void TryJump()
        {
            KeyCode jumpKey = brain.KeyWith(KeyBindingManager.Verb.Jump);
            bool correct = jumpKey != KeyCode.None && !brain.IsDead(jumpKey)
                && roomOf.TryGetValue(jumpKey, out int room) && room == current;
            if (!correct)
            {
                ended = true;
                DreamPortal.Load("Level0");
                return;
            }
            OpenFloor(current);
        }

        void OpenFloor(int room)
        {
            floorOpen = true;
            counting = false;
            floors[room].GetComponent<Collider>().enabled = false;
            floors[room].GetComponent<Renderer>().enabled = false;
            if (stepLabel != null) stepLabel.SetActive(false);
        }

        void Spend()
        {
            if (!counting || ended) return;
            steps--;
            stepText.text = HintText.Level3Steps + steps;
            if (steps > 0) return;
            ended = true;
            DreamPortal.Load("Level0");
        }

        void ShowSteps()
        {
            stepLabel = Bottom(HintText.Level3Steps + steps, new Vector2(0f, -24f));
            RectTransform plain = stepLabel.GetComponent<RectTransform>();
            plain.anchorMin = plain.anchorMax = new Vector2(0.5f, 1f);
            plain.pivot = new Vector2(0.5f, 1f);
            plain.anchoredPosition = new Vector2(0f, -24f);
            stepText = stepLabel.GetComponentInChildren<Text>();
            stepText.fontSize = 36;
            stepText.raycastTarget = false;
        }

        void ShowEyesPrompt()
        {
            eyesPrompt = Bottom(HintText.Level3PressEyes, new Vector2(0f, 80f));
        }

        void Deal()
        {
            int deadIndex = Random.Range(0, Letters.Length);
            KeyCode dead = Letters[deadIndex];
            brain.MarkDead(dead);

            List<int> far = new List<int>();
            for (int room = 0; room < 25; room++)
            {
                int x = room % 5;
                int z = room / 5;
                if (Mathf.Abs(x - 2) + z >= 3) far.Add(room);
            }
            int exitRoom = far[Random.Range(0, far.Count)];

            List<KeyCode> live = new List<KeyCode>();
            List<KeyCode> hosts = new List<KeyCode>();
            foreach (KeyCode key in Letters)
            {
                if (key == dead) continue;
                live.Add(key);
                if (key != KeyCode.Z) hosts.Add(key);
            }
            KeyCode jumpKey = hosts[Random.Range(0, hosts.Count)];
            List<int> rest = new List<int>();
            for (int room = 0; room < 25; room++)
            {
                if (room == exitRoom) continue;
                rest.Add(room);
            }
            for (int i = rest.Count - 1; i > 0; i--)
            {
                int swap = Random.Range(0, i + 1);
                int held = rest[i];
                rest[i] = rest[swap];
                rest[swap] = held;
            }
            int restIndex = 0;
            foreach (KeyCode key in live)
            {
                if (key == jumpKey) roomOf[key] = exitRoom;
                else roomOf[key] = rest[restIndex++];
            }
            brain.MoveVerbOnto(KeyBindingManager.Verb.Jump, jumpKey);
            brain.PlaceEyesOnZ();
            portalHost = jumpKey;
            portalCell = exitRoom;
        }

        void NoteJumpHost()
        {
            KeyCode jumpKey = brain.KeyWith(KeyBindingManager.Verb.Jump);
            if (jumpKey == portalHost) return;
            portalHost = jumpKey;
            if (jumpKey != KeyCode.None && roomOf.TryGetValue(jumpKey, out int mapped))
                portalCell = mapped;
        }

        void ShiftPortal()
        {
            if (portalCell < 0) return;
            Renderer tile = floors[portalCell].GetComponent<Renderer>();
            tile.sharedMaterial = tile.sharedMaterial == floorA ? floorB : floorA;
            int dest = portalCell;
            while (dest == portalCell) dest = Random.Range(0, floors.Length);
            Vector3 from = floors[portalCell].transform.localPosition;
            floors[portalCell].transform.localPosition = floors[dest].transform.localPosition;
            floors[dest].transform.localPosition = from;
            GameObject held = floors[portalCell];
            floors[portalCell] = floors[dest];
            floors[dest] = held;
            portalCell = dest;
            if (portalHost != KeyCode.None) roomOf[portalHost] = dest;
            spaceAt = -1;
            PlaceSpace();
        }

        void StepWithSquare(Vector2 arrow)
        {
            if (floorOpen && player.position.y < 0f) return;
            int x;
            int z;
            if (current < 0)
            {
                if (arrow.y <= 0f) return;
                if (player.position.z >= RoomCenter(2, 0).z) return;
                x = 2;
                z = 0;
            }
            else
            {
                x = current % 5;
                z = current / 5;
                if (arrow.x > 0f) x++;
                else if (arrow.x < 0f) x--;
                else if (arrow.y > 0f) z++;
                else if (arrow.y < 0f) z--;
                else return;
                if (x < 0 || x > 4 || z < 0 || z > 4) return;
            }
            Vector3 pos = control.Body.position;
            Vector3 center = RoomCenter(x, z);
            pos.x = center.x;
            pos.z = center.z;
            control.Body.position = pos;
            control.Body.velocity = new Vector3(0f, control.Body.velocity.y, 0f);
        }

        void PlaceSpace()
        {
            KeyCode jumpKey = brain.KeyWith(KeyBindingManager.Verb.Jump);
            int room;
            if (jumpKey == KeyCode.None || brain.IsDead(jumpKey) || !roomOf.TryGetValue(jumpKey, out room))
            {
                spaceRoom.gameObject.SetActive(false);
                spaceAt = -1;
                return;
            }
            if (room == spaceAt && spaceRoom.gameObject.activeSelf) return;
            Vector3 floor = floors[room].transform.localPosition;
            spaceRoom.localPosition = new Vector3(floor.x, 0f, floor.z);
            spaceRoom.gameObject.SetActive(true);
            spaceAt = room;
        }

        int CellAt(Vector3 world)
        {
            int x = Mathf.RoundToInt((world.x - mazeOrigin.x) / cell + 2f);
            int z = Mathf.RoundToInt((world.z - mazeOrigin.z) / cell + 2f);
            if (x < 0 || x > 4 || z < 0 || z > 4) return -1;
            Vector3 center = RoomCenter(x, z);
            if (Mathf.Abs(world.x - center.x) > cell * 0.42f) return -1;
            if (Mathf.Abs(world.z - center.z) > cell * 0.42f) return -1;
            return x + z * 5;
        }

        Vector3 RoomCenter(int x, int z)
        {
            return mazeOrigin + new Vector3((x - 2) * cell, 0f, (z - 2) * cell);
        }

        void BindMaze()
        {
            Transform level = GameObject.Find("Level3").transform;
            floors = new GameObject[25];
            ceilings = new Renderer[25];
            for (int z = 0; z < 5; z++)
            {
                for (int x = 0; x < 5; x++)
                {
                    int index = x + z * 5;
                    floors[index] = level.Find("Floor_" + x + "_" + z).gameObject;
                    ceilings[index] = level.Find("Ceiling_" + x + "_" + z).GetComponent<Renderer>();
                }
            }
            spaceRoom = level.Find("SpaceRoom");
            floorA = floors[0].GetComponent<Renderer>().sharedMaterial;
            floorB = floors[1].GetComponent<Renderer>().sharedMaterial;
            cell = floors[1].transform.position.x - floors[0].transform.position.x;
            Vector3 southWest = floors[0].transform.position;
            mazeOrigin = new Vector3(southWest.x + 2f * cell, 0f, southWest.z + 2f * cell);
        }

        void Say(string[] lines, System.Action then)
        {
            DialogueUIController.Instance.Open(lines, this, then);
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

        GameObject Bottom(string text, Vector2 position)
        {
            GameObject box = new GameObject(text, typeof(RectTransform));
            box.transform.SetParent(FindObjectOfType<Canvas>().transform, false);
            RectTransform rect = box.GetComponent<RectTransform>();
            rect.anchorMin = rect.anchorMax = new Vector2(0.5f, 0f);
            rect.pivot = new Vector2(0.5f, 0f);
            rect.anchoredPosition = position;
            rect.sizeDelta = new Vector2(720f, 88f);
            Image background = box.AddComponent<Image>();
            background.color = Color.white;
            background.raycastTarget = false;
            Printed(box.transform, text, 36);
            return box;
        }
    }
}
