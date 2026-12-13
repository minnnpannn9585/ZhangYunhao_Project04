using UnityEngine;
using Platformer.Core;
using Platformer.Dialogue;
using Platformer.KeyBinding;

namespace Platformer.UI
{
    /// <summary>Tab 打开键盘，Esc 关闭。方向键沿相邻键移动小方块。回车扣下或放下功能。</summary>
    [RequireComponent(typeof(KeyboardGridUI))]
    public class KeyRemapMenuController : SingletonBehaviour<KeyRemapMenuController>
    {
        KeyboardGridUI grid;
        bool open;
        Vector2 heldArrow;
        float nextStepAt;

        public bool IsOpen => open;

        public void OpenMenu()
        {
            if (!open) SetOpen(true);
        }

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
            if (grid != null) return;
            grid = GetComponent<KeyboardGridUI>();
            grid.SetVisible(false);
        }

        void Update()
        {
            if (StorySession.Level == 0 || KeyBindingManager.Cutscene) return;
            grid.SetBlackout(KeyBindingManager.Instance.Blackout);
            if (Input.GetKeyDown(KeyCode.Escape))
            {
                if (open) SetOpen(false);
                return;
            }
            if (Input.GetKeyDown(KeyCode.Tab))
            {
                if (DialogueUIController.Instance.IsOpen || open) return;
                SetOpen(true);
                return;
            }
            if (!open) return;
            if (DialogueUIController.Instance.IsOpen) return;

            KeyBindingManager brain = KeyBindingManager.Instance;
            Vector2 arrow = HeldArrow();
            if (arrow == Vector2.zero) heldArrow = Vector2.zero;
            else if (arrow != heldArrow)
            {
                heldArrow = arrow;
                nextStepAt = Time.time + (brain.TryStep(arrow) ? 0.16f : 1f);
            }
            else if (Time.time >= nextStepAt)
            {
                nextStepAt = Time.time + (brain.TryStep(arrow) ? 0.16f : 1f);
            }
            if (Input.GetKeyDown(KeyCode.Return) || Input.GetKeyDown(KeyCode.KeypadEnter)) brain.Confirm();
            grid.Refresh();
        }

        static Vector2 HeldArrow()
        {
            if (Input.GetKey(KeyCode.LeftArrow)) return Vector2.left;
            if (Input.GetKey(KeyCode.RightArrow)) return Vector2.right;
            if (Input.GetKey(KeyCode.UpArrow)) return Vector2.up;
            if (Input.GetKey(KeyCode.DownArrow)) return Vector2.down;
            return Vector2.zero;
        }

        void SetOpen(bool value)
        {
            if (open == value) return;
            open = value;
            grid.SetVisible(open);
            if (open) GameplayInputGate.Push();
            else GameplayInputGate.Pop();
        }
    }
}
