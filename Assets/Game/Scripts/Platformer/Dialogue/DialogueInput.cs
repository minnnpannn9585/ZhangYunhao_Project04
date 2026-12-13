using UnityEngine;

namespace Platformer.Dialogue
{
    /// <summary>
    /// 对话框已经打开时：回车下一句，最后一句再按回车关闭。F 也可以关闭。
    /// 键盘同时开着时，回车和 F 仍先交给对话。
    /// 不决定显示哪段文字，也不修改关卡。
    /// </summary>
    [DefaultExecutionOrder(20)]
    public class DialogueInput : MonoBehaviour
    {
        private void Update()
        {
            var box = DialogueUIController.Instance;
            if (!box.IsOpen || box.OpenedThisFrame) return;

            if (Input.GetKeyDown(KeyCode.F))
            {
                box.Close();
                return;
            }

            if (Input.GetKeyDown(KeyCode.Return) || Input.GetKeyDown(KeyCode.KeypadEnter))
            {
                if (!box.Next()) box.Close();
            }
        }
    }
}
