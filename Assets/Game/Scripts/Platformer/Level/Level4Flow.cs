using System.Collections.Generic;
using Platformer.Dialogue;
using Platformer.KeyBinding;
using Platformer.Player;
using Platformer.UI;
using StarterAssets;
using UnityEngine;

namespace Platformer.Level
{
    /// <summary>
    /// 关卡 4。表世界走山路，里世界是 5×11 的键位方块。带着第一人称的键切换视角，开局在里世界。
    /// </summary>
    [DefaultExecutionOrder(60)]
    public class Level4Flow : MonoBehaviour
    {
        const int Width = 11;
        const int Height = 5;
        const float Cell = 6f;

        static readonly KeyCode[] Top = { KeyCode.Q, KeyCode.W, KeyCode.E, KeyCode.R, KeyCode.T, KeyCode.Y, KeyCode.U, KeyCode.I, KeyCode.O, KeyCode.P };
        static readonly KeyCode[] Home = { KeyCode.A, KeyCode.S, KeyCode.D, KeyCode.F, KeyCode.G, KeyCode.H, KeyCode.J, KeyCode.K, KeyCode.L };
        static readonly KeyCode[] Bottom = { KeyCode.Z, KeyCode.X, KeyCode.C, KeyCode.V, KeyCode.B, KeyCode.N, KeyCode.M };
        class Tile
        {
            public KeyCode key;
            public int x;
            public int y;
            public int w;
            public Transform body;
        }

        public static bool TextClear;
        public static bool BlinkWaiting;

        Transform level;
        Transform cube;
        Transform flyPad;
        Transform portal;
        Transform[] steps;
        Vector3[] stepHome;
        Vector3[] stepLast;
        Transform[] hazards;
        Tile[] tiles;
        Tile stood;
        int cellX;
        int cellY;
        readonly Dictionary<KeyCode, Tile> byKey = new Dictionary<KeyCode, Tile>();
        ThirdPersonCamera follow;
        KeyBindingManager brain;
        ThirdPersonController control;
        float nextHerd;
        Transform[] route;
        bool[] reached;
        bool notedSpawn;
        int nudgeSign = 1;
        float blinkLeft;
        Transform innerRoot;
        readonly Vector3 roomCenter = new Vector3(0f, 12f, 52f);
        Transform[] stairs;
        int lastStair = -1;
        float slide;
        float slideGoal;
        int slideSign = 1;
        bool won;
        bool ended;

        void Awake()
        {
            TextClear = false;
            BlinkWaiting = false;
            KeyBindingManager.NeedTouch = true;
            level = GameObject.Find("Level4").transform;
            innerRoot = level.Find("InnerWorld");
            if (innerRoot == null)
                throw new System.InvalidOperationException("Level4 scene is missing InnerWorld.");
            cube = innerRoot.Find("InnerCube");
            flyPad = level.Find("FlyPad");
            portal = InactivePortal();
            portal.GetComponent<DreamPortal>().enabled = false;
            portal.gameObject.SetActive(false);
            follow = Camera.main.GetComponent<ThirdPersonCamera>();
            brain = KeyBindingManager.Instance;
            control = GameObject.FindGameObjectWithTag("Player").GetComponent<ThirdPersonController>();
            hazards = new Transform[4];
            for (int i = 0; i < hazards.Length; i++) hazards[i] = innerRoot.Find("Hazard_" + i);
            steps = new Transform[4];
            stepHome = new Vector3[4];
            stepLast = new Vector3[4];
            for (int i = 0; i < steps.Length; i++)
            {
                steps[i] = level.Find("ShiftStep_" + i);
                steps[i].gameObject.AddComponent<KinematicMover>();
                stepHome[i] = steps[i].position;
                stepLast[i] = stepHome[i];
            }
            brain.PlaceEyesOnZ();
            BuildTiles();
            PlaceCube(brain.Square);
            BuildStairs();
            string[] routeNames =
            {
                "StartPad", "LandPad",
                "ShiftStep_0", "ShiftStep_1", "ShiftStep_2", "ShiftStep_3",
                "BlinkLedge", "BlinkTop", "FlyPad",
            };
            route = new Transform[routeNames.Length];
            reached = new bool[routeNames.Length];
            for (int i = 0; i < routeNames.Length; i++) route[i] = level.Find(routeNames[i]);
            follow.SetTarget(WorldMusic.Inner ? cube : control.transform);
        }

        static Transform InactivePortal()
        {
            DreamPortal[] portals = Resources.FindObjectsOfTypeAll<DreamPortal>();
            for (int i = 0; i < portals.Length; i++)
            {
                if (!portals[i].gameObject.scene.IsValid()) continue;
                if (portals[i].name != "PlaceholderPortal") continue;
                return portals[i].transform;
            }
            throw new System.InvalidOperationException("Level4 scene is missing PlaceholderPortal.");
        }

        void Start()
        {
            DialogueUIController.Instance.Open(HintText.NarratorLevel4, this, null);
        }

        void OnDestroy()
        {
            KeyBindingManager.NeedTouch = false;
            KeyBindingManager.Touched = false;
            TextClear = false;
            BlinkWaiting = false;
        }

        void Update()
        {
            if (ended) return;
            if (brain.EyesTapped) WorldMusic.Inner = !WorldMusic.Inner;
            follow.SetTarget(WorldMusic.Inner ? cube : control.transform);
            follow.SetClipIgnore(null);
            follow.SetFraming(3.2f, 1.5f);
            follow.RestoreNearClip();
            follow.RestoreFarClip();
            if (!follow.enabled) follow.enabled = true;
            Climb();
            HoldBlink();
            MoveCursor();
            Herd();
            ReachPad();
            KeyBindingManager.Touched = Touching(byKey[brain.Square]);
            if (!KeyRemapMenuController.Instance.IsOpen && Input.GetKeyDown(KeyCode.Return) && KeyBindingManager.Touched)
                brain.Confirm();
            ShowHazards();
            if (portal.gameObject.activeSelf && control.GetComponent<Collider>().bounds.Intersects(portal.GetComponent<Collider>().bounds))
            {
                ended = true;
                DreamMemory.Victory = true;
                DreamPortal.Load("Level0");
                return;
            }
            TryWin();
        }

        void FixedUpdate()
        {
            float previous = slide;
            slide = Mathf.MoveTowards(slide, slideGoal, 6f * Time.fixedDeltaTime);
            if (Mathf.Abs(slide - previous) < 0.000001f) return;
            for (int i = 0; i < steps.Length; i++)
            {
                Vector3 next = stepHome[i] + Vector3.right * slide;
                steps[i].GetComponent<KinematicMover>().Pose(next, Quaternion.identity);
                Vector3 delta = next - stepLast[i];
                stepLast[i] = next;
                if (delta.sqrMagnitude < 0.000001f) continue;
                if (!Standing(control.Body, steps[i])) continue;
                control.Body.position += delta;
            }
        }

        void BuildStairs()
        {
            string[] names = { "ShiftStep_0", "ShiftStep_1", "ShiftStep_2", "ShiftStep_3", "BlinkTop", "FlyPad" };
            stairs = new Transform[names.Length];
            for (int i = 0; i < names.Length; i++) stairs[i] = level.Find(names[i]);
        }

        void Climb()
        {
            if (!control.Grounded) return;
            int now = StairUnder();
            if (now < 0) return;
            if (now > lastStair)
            {
                slideGoal += 1.6f * slideSign;
                slideSign = -slideSign;
            }
            lastStair = now;
        }

        int StairUnder()
        {
            int found = -1;
            float height = float.MinValue;
            for (int i = 0; i < stairs.Length; i++)
            {
                if (!Standing(control.Body, stairs[i])) continue;
                float top = stairs[i].position.y;
                if (top < height) continue;
                height = top;
                found = i;
            }
            return found;
        }

        void BuildTiles()
        {
            List<Tile> list = new List<Tile>();
            AddRow(list, Top, 4, 0, 1);
            AddRow(list, Home, 3, 0, 1);
            AddRow(list, Bottom, 2, 0, 1);
            list.Add(new Tile { key = KeyCode.Space, x = 3, y = 0, w = 5, body = level.Find("InnerWorld/Key_Space") });
            tiles = list.ToArray();
            foreach (Tile tile in tiles) byKey[tile.key] = tile;
        }

        static void AddRow(List<Tile> list, KeyCode[] keys, int y, int x0, int width)
        {
            for (int i = 0; i < keys.Length; i++)
            {
                list.Add(new Tile
                {
                    key = keys[i],
                    x = x0 + i,
                    y = y,
                    w = width,
                    body = GameObject.Find("Level4").transform.Find("InnerWorld/Key_" + keys[i]),
                });
            }
        }

        Vector3 LevelLocal(Tile tile)
        {
            float x = -30f + (tile.x + (tile.w - 1) * 0.5f) * Cell;
            float z = 40f + tile.y * Cell;
            return new Vector3(x, 6f, z);
        }

        Vector3 CellPos(Tile tile)
        {
            Vector3 local = LevelLocal(tile);
            if (innerRoot == null) return level.TransformPoint(local);
            return innerRoot.TransformPoint(local - roomCenter);
        }

        void PlaceCube(KeyCode key)
        {
            stood = byKey[key];
            cellX = stood.x + (stood.w - 1) / 2;
            cellY = stood.y;
            brain.PlaceSquare(key);
            Sit();
        }

        void Sit()
        {
            float seat = stood.body.localScale.y * 0.5f + cube.localScale.y * 0.5f;
            Vector3 local = new Vector3(-30f + cellX * Cell, 6f + seat, 40f + cellY * Cell);
            if (innerRoot == null)
            {
                cube.position = level.TransformPoint(local);
                return;
            }
            cube.localPosition = local - roomCenter;
        }

        void MoveCursor()
        {
            if (KeyRemapMenuController.Instance.IsOpen) return;
            Vector2 arrow = ArrowDown();
            if (arrow == Vector2.zero) return;
            Step(arrow);
        }

        static Vector2 ArrowDown()
        {
            if (Input.GetKeyDown(KeyCode.LeftArrow)) return Vector2.left;
            if (Input.GetKeyDown(KeyCode.RightArrow)) return Vector2.right;
            if (Input.GetKeyDown(KeyCode.UpArrow)) return Vector2.up;
            if (Input.GetKeyDown(KeyCode.DownArrow)) return Vector2.down;
            return Vector2.zero;
        }

        void Step(Vector2 arrow)
        {
            Vector3 world = Quaternion.Euler(0f, ThirdPersonCamera.FacingYaw(), 0f) * new Vector3(arrow.x, 0f, arrow.y);
            int dx = world.x > 0.5f ? 1 : world.x < -0.5f ? -1 : 0;
            int dy = world.z > 0.5f ? 1 : world.z < -0.5f ? -1 : 0;
            if (dx == 0 && dy == 0) return;
            Tile next = TileAt(cellX + dx, cellY + dy);
            if (next == null)
            {
                Fail();
                return;
            }
            stood = next;
            cellX += dx;
            cellY += dy;
            brain.PlaceSquare(next.key);
            Sit();
        }

        Tile TileAt(int x, int y)
        {
            foreach (Tile tile in tiles)
            {
                if (tile.y != y || x < tile.x || x >= tile.x + tile.w) continue;
                return tile;
            }
            return null;
        }

        void Herd()
        {
            Vector2 axis = PressedMove();
            if (axis == Vector2.zero)
            {
                nextHerd = 0f;
                return;
            }
            if (nextHerd > 0f && Time.time < nextHerd) return;
            nextHerd = Time.time + 0.08f;
            Vector3 world = Quaternion.Euler(0f, ThirdPersonCamera.FacingYaw(), 0f) * new Vector3(axis.x, 0f, axis.y);
            int dx = world.x > 0.5f ? 1 : world.x < -0.5f ? -1 : 0;
            int dy = world.z > 0.5f ? 1 : world.z < -0.5f ? -1 : 0;
            if (dx == 0 && dy == 0) return;
            Shift(dx, dy);
        }

        Vector2 PressedMove()
        {
            Vector2 sum = Vector2.zero;
            foreach (Tile tile in tiles)
            {
                if (tile.key == brain.Square || brain.IsDead(tile.key)) continue;
                if (brain.VerbOn(tile.key) != KeyBindingManager.Verb.Move) continue;
                if (!Input.GetKey(tile.key)) continue;
                sum += brain.AxisOn(tile.key);
            }
            return sum;
        }

        void Shift(int dx, int dy)
        {
            System.Array.Sort(tiles, (a, b) => (b.x * dx + b.y * dy) - (a.x * dx + a.y * dy));
            bool[,] taken = Occupied();
            foreach (Tile tile in tiles)
            {
                int nx = tile.x + dx;
                int ny = tile.y + dy;
                if (!Fits(nx, ny, tile.w, taken)) continue;
                Clear(tile, taken);
                tile.x = nx;
                tile.y = ny;
                if (tile == stood)
                {
                    cellX += dx;
                    cellY += dy;
                }
                Fill(tile, taken);
            }
            Apply();
        }

        void ReachPad()
        {
            if (!control.Grounded) return;
            for (int i = 0; i < route.Length; i++)
            {
                if (!Standing(control.Body, route[i])) continue;
                if (reached[i]) return;
                reached[i] = true;
                if (!notedSpawn)
                {
                    notedSpawn = true;
                    return;
                }
                NudgeWorld();
                return;
            }
        }

        void NudgeWorld()
        {
            int dx = nudgeSign;
            if (!FitsAll(dx)) dx = -dx;
            if (!FitsAll(dx)) return;
            nudgeSign = -dx;
            foreach (Tile tile in tiles)
            {
                tile.x += dx;
                if (tile == stood) cellX += dx;
            }
            Apply();
        }

        bool FitsAll(int dx)
        {
            foreach (Tile tile in tiles)
            {
                int x = tile.x + dx;
                if (x < 0 || x + tile.w > Width) return false;
            }
            return true;
        }

        bool Fits(int x, int y, int w, bool[,] taken)
        {
            if (y < 0 || y >= Height || x < 0 || x + w > Width) return false;
            for (int i = 0; i < w; i++)
            {
                if (taken[x + i, y]) return false;
            }
            return true;
        }

        bool[,] Occupied()
        {
            bool[,] taken = new bool[Width, Height];
            foreach (Tile tile in tiles) Fill(tile, taken);
            return taken;
        }

        static void Fill(Tile tile, bool[,] taken)
        {
            for (int i = 0; i < tile.w; i++) taken[tile.x + i, tile.y] = true;
        }

        static void Clear(Tile tile, bool[,] taken)
        {
            for (int i = 0; i < tile.w; i++) taken[tile.x + i, tile.y] = false;
        }

        void Apply()
        {
            foreach (Tile tile in tiles) tile.body.position = CellPos(tile);
            Sit();
        }

        void ShowHazards()
        {
            int used = 0;
            foreach (Tile tile in tiles)
            {
                bool show = tile.key != brain.Square && !brain.IsDead(tile.key) && Input.GetKey(tile.key);
                if (!show || used >= hazards.Length) continue;
                hazards[used].gameObject.SetActive(true);
                hazards[used].position = tile.body.position + Vector3.up * (tile.body.lossyScale.y * 0.5f + hazards[used].lossyScale.y * 0.5f);
                if (cube.GetComponent<Collider>().bounds.Intersects(hazards[used].GetComponent<Collider>().bounds))
                {
                    Fail();
                    return;
                }
                used++;
            }
            for (int i = used; i < hazards.Length; i++) hazards[i].gameObject.SetActive(false);
        }

        bool Touching(Tile tile)
        {
            return cube.GetComponent<Collider>().bounds.Intersects(tile.body.GetComponent<Collider>().bounds);
        }

        void TryWin()
        {
            if (won) return;
            if (brain.Square != KeyCode.R || !Touching(byKey[KeyCode.R])) return;
            if (!Standing(control.Body, flyPad)) return;
            won = true;
            TextClear = true;
            DialogueUIController.Instance.Open(new[] { HintText.Level4Thanks }, this, OpenPortal);
        }

        void OpenPortal()
        {
            portal.gameObject.SetActive(true);
        }

        void Fail()
        {
            if (ended) return;
            ended = true;
            DreamPortal.Load("Level0");
        }

        void HoldBlink()
        {
            if (BlinkWaiting && WorldMusic.Inner)
            {
                BlinkWaiting = false;
                blinkLeft = 1f;
                KeyRemapMenuController.Instance.GetComponent<KeyboardGridUI>().ReplayBlink();
            }
            if (blinkLeft <= 0f) return;
            blinkLeft -= Time.deltaTime;
            if (blinkLeft > 0f) return;
            if (!KeyBindingManager.Instance.Blackout)
                KeyRemapMenuController.Instance.GetComponent<KeyboardGridUI>().SetBlackout(false);
        }

        static bool Standing(Rigidbody body, Transform pad)
        {
            Bounds feet = body.GetComponent<Collider>().bounds;
            Bounds top = pad.GetComponent<Collider>().bounds;
            if (feet.min.y > top.max.y + 0.35f || feet.min.y < top.max.y - 0.45f) return false;
            return feet.min.x < top.max.x && feet.max.x > top.min.x && feet.min.z < top.max.z && feet.max.z > top.min.z;
        }

        public static string Corrupt(string text)
        {
            char[] chars = text.ToCharArray();
            for (int i = 0; i < chars.Length; i++)
            {
                if (char.IsWhiteSpace(chars[i])) continue;
                int hash = chars[i] * 131 + i * 17;
                chars[i] = (char)('a' + Mathf.Abs(hash % 26));
            }
            return new string(chars);
        }
    }
}
