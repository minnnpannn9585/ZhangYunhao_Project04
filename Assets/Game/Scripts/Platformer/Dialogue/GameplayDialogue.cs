using System;

namespace Platformer.Dialogue
{
    /// <summary>
    /// NPC、陷阱、机关打开对话框。句子写在 Dialogue 资产的 lines 里，多加一行就会多一页。
    /// 会改关卡的代码放在 onClosed。
    /// </summary>
    public static class GameplayDialogue
    {
        public static void Play(DialogueData data, Action onClosed = null)
        {
            Play(data, StorySession.Voice, onClosed);
        }

        public static void Play(DialogueData data, StoryVoice voice, Action onClosed)
        {
            DialogueUIController.Instance.Open(
                data.Lines, data, onClosed, StorySession.FontName(voice), StorySession.FontSize(voice));
        }
    }
}
