using System.Collections.Generic;
using UnityEngine;
using Platformer.Core;
using Platformer.Dialogue;
using Platformer.Player;

namespace Platformer.KeyBinding
{
    /// <summary>
    /// 27 个键各有一个功能，也可以是空的。
    /// 小方块踩住的键每帧都算按下，并且跳过检测。
    /// 手里的功能只有按住脚下那一键时才生效，按一下一下，按住就持续。
    /// 移动、跳跃、眨眼、呼吸叠在一起，不给组合单独写效果。
    /// </summary>
    [DefaultExecutionOrder(-100)]
    public class KeyBindingManager : SingletonBehaviour<KeyBindingManager>
    {
        public enum Verb { None, Move, Jump, Blink, Breath, Eyes }

        const int BlinkPeriod = 120;
        const int BlinkFrames = 60;

        public struct Function
        {
            public Verb verb;
            public Vector2 axis;
            public int period;
            public int duration;
        }

        public struct Face
        {
            public KeyCode key;
            public Vector2 position;
            public Vector2 size;
            public string title;
            public bool cursor;
        }

        public struct Motion
        {
            public Vector3 horizontal;
            public bool sustainUp;
            public bool jumpImpulse;
            public bool cutRise;
        }

        struct Press
        {
            public KeyCode key;
            public Function function;
            public bool forced;
        }

        static readonly KeyCode[] top = Row("Q W E R T Y U I O P");
        static readonly KeyCode[] home = Row("A S D F G H J K L");
        static readonly KeyCode[] bottom = Row("Z X C V B N M");

        static readonly HashSet<KeyCode> dead = new HashSet<KeyCode>();
        static Dictionary<KeyCode, Function> board;
        static Dictionary<KeyCode, Vector2> positions;
        static readonly Press[] presses = new Press[40];
        static int pressCount;
        static KeyCode cursor = KeyCode.L;
        static Function carry;
        static KeyCode spaceReturn = KeyCode.B;
        static int blinkTick;
        static bool blackout;
        static bool jumpUsed;
        static bool jumpAllowedInAir;
        public static bool Cutscene;
        public bool Blackout => blackout;
        public bool BreathAuto { get; private set; }
        public bool BreathPressed { get; private set; }
        public bool JumpTapped { get; private set; }
        public bool EyesTapped { get; private set; }
        public static bool RoomBlink;
        static bool wasBlind;
        const float Grid = 94f;
        const float KeyWidth = 86f;
        const float KeyHeight = 65f;
        public KeyCode Square => cursor;

        public void PlaceSquare(KeyCode key)
        {
            cursor = key;
        }
        public bool IsDead(KeyCode key) => dead.Contains(key);
        public bool BlinkUsesVideo => StorySession.Level == 4;
        public string CarryingLabel => NameOf(carry);
        public Verb CarryingVerb => carry.verb;
        public Vector2 CarryingAxis => carry.axis;

        protected override void Awake()
        {
            base.Awake();
            Prepare();
        }

        protected override void OnEnable()
        {
            base.OnEnable();
            Prepare();
        }

        void Prepare()
        {
            if (Instance != this) return;
            if (GetComponent<PianoKeys>() == null) gameObject.AddComponent<PianoKeys>();
            if (board != null) return;
            board = new Dictionary<KeyCode, Function>();
            positions = new Dictionary<KeyCode, Vector2>();
            PlaceRow(top, 4, 0f);
            PlaceRow(home, 3, KeyWidth * 0.25f);
            PlaceRow(bottom, 2, KeyWidth * 0.75f);
            positions[KeyCode.Space] = new Vector2(0f, -136f);
            FillInitialBoard();
        }

        public void ResetToInitial()
        {
            FillInitialBoard();
        }

        public void StandOnBreath()
        {
            foreach (KeyValuePair<KeyCode, Function> pair in board)
            {
                if (pair.Value.verb != Verb.Breath) continue;
                cursor = pair.Key;
                return;
            }
            cursor = KeyCode.B;
        }

        void FillInitialBoard()
        {
            dead.Clear();
            RoomBlink = false;
            wasBlind = false;
            foreach (KeyCode key in positions.Keys)
                board[key] = default;
            board[KeyCode.W] = Move(new Vector2(0f, 1f));
            board[KeyCode.A] = Move(new Vector2(-1f, 0f));
            board[KeyCode.S] = Move(new Vector2(0f, -1f));
            board[KeyCode.D] = Move(new Vector2(1f, 0f));
            board[KeyCode.B] = new Function { verb = Verb.Breath };
            board[KeyCode.Space] = new Function { verb = Verb.Jump };
            board[KeyCode.L] = new Function { verb = Verb.Blink, period = BlinkPeriod, duration = BlinkFrames };
            cursor = KeyCode.L;
            carry = default;
            spaceReturn = KeyCode.B;
            blinkTick = 0;
            blackout = false;
            jumpUsed = false;
            jumpAllowedInAir = false;
            BreathAuto = false;
            BreathPressed = false;
            pressCount = 0;
        }

        void Update()
        {
            if (StorySession.Level == 0 || Cutscene)
            {
                blinkTick = 0;
                blackout = false;
                return;
            }
            Gather();
            if (StorySession.Level == 3)
            {
                blinkTick = 0;
                blackout = RoomBlink;
                return;
            }
            int period = 0;
            for (int i = 0; i < pressCount; i++)
            {
                if (presses[i].function.verb != Verb.Blink) continue;
                period = presses[i].function.period;
            }
            if (period == 0)
            {
                blinkTick = 0;
                blackout = false;
                return;
            }
            blinkTick++;
            int frames = StorySession.Level == 4 ? 60 : 30;
            blackout = (blinkTick - 1) % period < frames;
        }

        public Motion Evaluate(bool grounded, float cameraYaw)
        {
            if (StorySession.Level == 0 || Cutscene) return new Motion();
            Gather();

            Vector2 axis = Vector2.zero;
            bool forcedJump = false;
            bool gatedJump = false;
            BreathAuto = false;
            BreathPressed = false;
            JumpTapped = false;
            EyesTapped = false;
            for (int i = 0; i < pressCount; i++)
            {
                Press press = presses[i];
                if (press.function.verb == Verb.Move) axis += press.function.axis;
                if (press.function.verb == Verb.Jump)
                {
                    if (press.forced) forcedJump = true;
                    else
                    {
                        gatedJump = true;
                        if (Input.GetKeyDown(press.key)) JumpTapped = true;
                    }
                }
                if (press.function.verb == Verb.Eyes && Input.GetKeyDown(press.key))
                    EyesTapped = true;
                if (press.function.verb != Verb.Breath) continue;
                if (press.forced) BreathAuto = true;
                else if (Input.GetKeyDown(press.key)) BreathPressed = true;
            }
            if (axis.sqrMagnitude > 1f) axis.Normalize();

            bool blind = blackout || (StorySession.Level == 3 && RoomBlink);
            bool blinkJump = blind && !wasBlind && (gatedJump || forcedJump || JumpTapped);
            if (blind && JumpTapped) blinkJump = true;
            if (blinkJump)
            {
                jumpUsed = false;
                jumpAllowedInAir = true;
            }
            wasBlind = blind;
            if (blind) axis = Vector2.zero;

            if (blind)
            {
                jumpUsed = false;
                jumpAllowedInAir = true;
            }
            else if (!gatedJump)
            {
                jumpUsed = false;
                jumpAllowedInAir = false;
            }

            bool sustain = forcedJump && !blind;
            bool impulse = blinkJump || (!forcedJump && gatedJump && !blind && !jumpUsed && (grounded || jumpAllowedInAir));
            if (impulse)
            {
                jumpUsed = true;
                jumpAllowedInAir = false;
            }

            Motion motion = new Motion();
            motion.horizontal = Quaternion.Euler(0f, cameraYaw, 0f) * new Vector3(axis.x, 0f, axis.y);
            motion.sustainUp = sustain;
            motion.jumpImpulse = impulse;
            motion.cutRise = blind && !blinkJump;
            return motion;
        }

        public void MarkDead(KeyCode key)
        {
            dead.Add(key);
        }

        public Verb VerbOn(KeyCode key)
        {
            return board[key].verb;
        }

        public Vector2 AxisOn(KeyCode key)
        {
            return board[key].axis;
        }

        public KeyCode KeyWith(Verb verb)
        {
            if (carry.verb == verb) return KeyCode.None;
            foreach (KeyValuePair<KeyCode, Function> pair in board)
            {
                if (pair.Value.verb != verb) continue;
                return pair.Key;
            }
            return KeyCode.None;
        }

        public void MoveVerbOnto(Verb verb, KeyCode destination)
        {
            if (carry.verb == verb)
            {
                Function displaced = board[destination];
                board[destination] = carry;
                carry = displaced;
                return;
            }
            KeyCode from = KeyWith(verb);
            if (from == KeyCode.None)
            {
                board[destination] = VerbFunction(verb);
                return;
            }
            if (from == destination) return;
            Function previous = board[destination];
            board[destination] = board[from];
            board[from] = previous;
        }

        public void PlaceEyesOnZ()
        {
            if (KeyWith(Verb.Eyes) == KeyCode.Z) return;
            if (carry.verb == Verb.Eyes)
            {
                MoveVerbOnto(Verb.Eyes, KeyCode.Z);
                return;
            }
            if (board[KeyCode.Z].verb != Verb.None)
            {
                KeyCode empty = EmptyKey();
                board[empty] = board[KeyCode.Z];
                board[KeyCode.Z] = default;
            }
            MoveVerbOnto(Verb.Eyes, KeyCode.Z);
        }

        static KeyCode EmptyKey()
        {
            if (board[KeyCode.Space].verb == Verb.None) return KeyCode.Space;
            foreach (KeyValuePair<KeyCode, Function> pair in board)
            {
                if (pair.Value.verb != Verb.None) continue;
                return pair.Key;
            }
            return KeyCode.Space;
        }

        static Function VerbFunction(Verb verb)
        {
            if (verb == Verb.Jump) return new Function { verb = Verb.Jump };
            if (verb == Verb.Breath) return new Function { verb = Verb.Breath };
            if (verb == Verb.Eyes) return new Function { verb = Verb.Eyes };
            if (verb == Verb.Blink) return new Function { verb = Verb.Blink, period = BlinkPeriod, duration = BlinkFrames };
            return default;
        }

        public Vector2 SquareStep { get; private set; }

        public bool TryStep(Vector2 arrow)
        {
            KeyCode next = Neighbor(cursor, arrow);
            if (next == KeyCode.None) return false;
            if (next == KeyCode.Space) spaceReturn = cursor;
            SquareStep = arrow;
            cursor = next;
            return true;
        }

        public static bool NeedTouch;
        public static bool Touched;

        public bool Confirm()
        {
            if (NeedTouch && !Touched) return false;
            Function here = board[cursor];
            if (carry.verb == Verb.None)
            {
                if (here.verb == Verb.None) return false;
                carry = here;
                board[cursor] = default;
                return true;
            }
            if (here.verb != Verb.None) return false;
            board[cursor] = carry;
            carry = default;
            return true;
        }

        public IEnumerable<Face> Faces()
        {
            foreach (KeyValuePair<KeyCode, Vector2> pair in positions)
            {
                yield return new Face
                {
                    key = pair.Key,
                    position = pair.Value,
                    size = pair.Key == KeyCode.Space ? new Vector2(Grid * 4f + KeyWidth, KeyHeight) : new Vector2(KeyWidth, KeyHeight),
                    title = Title(pair.Key, board[pair.Key]),
                    cursor = pair.Key == cursor,
                };
            }
        }

        public Vector2 Position(KeyCode key) => positions[key];

        static void Gather()
        {
            pressCount = 0;
            Add(cursor, board[cursor], true);
            if (GameplayInputGate.IsLocked) return;
            if (Input.GetKey(cursor)) Add(cursor, carry, false);
            foreach (KeyValuePair<KeyCode, Function> pair in board)
            {
                if (Input.GetKey(pair.Key)) Add(pair.Key, pair.Value, false);
            }
        }

        static void Add(KeyCode key, Function function, bool forced)
        {
            if (function.verb == Verb.None || dead.Contains(key)) return;
            presses[pressCount++] = new Press { key = key, function = function, forced = forced };
        }

        static KeyCode Neighbor(KeyCode key, Vector2 arrow)
        {
            if (arrow.x != 0f) return Horizontal(key, arrow.x > 0f ? 1 : -1);
            if (arrow.y > 0f) return Up(key);
            if (arrow.y < 0f) return Down(key);
            return KeyCode.None;
        }

        static KeyCode Horizontal(KeyCode key, int step)
        {
            KeyCode[] row = RowOf(key);
            if (row == null) return KeyCode.None;
            int index = System.Array.IndexOf(row, key);
            int next = index + step;
            if (next < 0 || next >= row.Length) return KeyCode.None;
            return row[next];
        }

        static KeyCode Up(KeyCode key)
        {
            if (key == KeyCode.Space) return spaceReturn;
            return Seek(key, 1);
        }

        static KeyCode Down(KeyCode key)
        {
            return Seek(key, -1);
        }

        static KeyCode Seek(KeyCode key, int dir)
        {
            int column = ColumnOf(key);
            int row = GridRow(key);
            for (int next = row + dir; next >= 0 && next < 5; next += dir)
            {
                KeyCode found = KeyInCell(column, next);
                if (found == KeyCode.None) continue;
                return found;
            }
            return KeyCode.None;
        }

        static int ColumnOf(KeyCode key)
        {
            int index = System.Array.IndexOf(top, key);
            if (index >= 0) return index;
            index = System.Array.IndexOf(home, key);
            if (index >= 0) return index;
            index = System.Array.IndexOf(bottom, key);
            if (index >= 0) return index;
            return 5;
        }

        static int GridRow(KeyCode key)
        {
            if (System.Array.IndexOf(top, key) >= 0) return 4;
            if (System.Array.IndexOf(home, key) >= 0) return 3;
            if (System.Array.IndexOf(bottom, key) >= 0) return 2;
            return 0;
        }

        static KeyCode KeyInCell(int column, int row)
        {
            if (row == 4 && column >= 0 && column < top.Length) return top[column];
            if (row == 3 && column >= 0 && column < home.Length) return home[column];
            if (row == 2 && column >= 0 && column < bottom.Length) return bottom[column];
            if (row == 0 && column >= 3 && column <= 7) return KeyCode.Space;
            return KeyCode.None;
        }

        static void PlaceRow(KeyCode[] row, int gridRow, float shift)
        {
            float y = gridRow == 4 ? 124f : gridRow == 3 ? 41f : -41f;
            for (int i = 0; i < row.Length; i++)
                positions[row[i]] = new Vector2((i - 4.5f) * Grid + shift, y);
        }

        static KeyCode[] RowOf(KeyCode key)
        {
            if (System.Array.IndexOf(top, key) >= 0) return top;
            if (System.Array.IndexOf(home, key) >= 0) return home;
            if (System.Array.IndexOf(bottom, key) >= 0) return bottom;
            return null;
        }

        static KeyCode[] Row(string names)
        {
            string[] parts = names.Split(' ');
            KeyCode[] keys = new KeyCode[parts.Length];
            for (int i = 0; i < parts.Length; i++)
                keys[i] = (KeyCode)System.Enum.Parse(typeof(KeyCode), parts[i]);
            return keys;
        }

        static Function Move(Vector2 axis)
        {
            return new Function { verb = Verb.Move, axis = axis };
        }

        static string Title(KeyCode key, Function function)
        {
            string letter = key == KeyCode.Space ? "Space" : key.ToString();
            string functionName = NameOf(function);
            if (functionName.Length == 0) return letter;
            return letter + "\n" + functionName;
        }

        static string NameOf(Function function)
        {
            if (function.verb == Verb.Move && function.axis.y > 0f) return "Forward";
            if (function.verb == Verb.Move && function.axis.y < 0f) return "Back";
            if (function.verb == Verb.Move && function.axis.x < 0f) return "Left";
            if (function.verb == Verb.Move && function.axis.x > 0f) return "Right";
            if (function.verb == Verb.Jump) return "Jump";
            if (function.verb == Verb.Blink) return "Blink";
            if (function.verb == Verb.Breath) return "Breath";
            if (function.verb == Verb.Eyes) return "First person";
            return "";
        }
    }
}
