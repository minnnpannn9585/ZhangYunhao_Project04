using Platformer.Player;
using Platformer.UI;
using UnityEngine;

namespace Platformer.Dialogue
{
    /// <summary>空地上按 F，打开当前角色在当前关卡的旁白。不改关卡。</summary>
    [DefaultExecutionOrder(10)]
    public class HintDialogue : MonoBehaviour
    {
        private void Update()
        {
            if (StorySession.Level == 0) return;
            if (!Input.GetKeyDown(KeyCode.F)) return;
            if (KeyRemapMenuController.Instance.IsOpen) return;
            if (DialogueUIController.Instance.IsOpen) return;
            if (PlayerInteractor.UsedInteractThisFrame) return;

            DialogueUIController.Instance.Open(
                StorySession.Lines(),
                StorySession.Voice,
                null,
                StorySession.FontName(),
                StorySession.FontSize(StorySession.Voice));
        }
    }
}
