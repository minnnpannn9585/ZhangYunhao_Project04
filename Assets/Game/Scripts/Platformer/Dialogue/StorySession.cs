namespace Platformer.Dialogue
{
    /// <summary>
    /// 谁在说话。现在只有旁白。
    /// 旁白就是玩家正在操控的角色，中期之前不要在句子里点破。
    /// 以后换人：在这里加一项，再到 <see cref="HintText"/> 和 FontName 里各加一处。
    /// </summary>
    public enum StoryVoice
    {
        Narrator,
    }

    /// <summary>
    /// 当前说话的人和当前关卡。文本框只问这里要句子和字体。
    /// </summary>
    public static class StorySession
    {
        public static StoryVoice Voice { get; private set; } = StoryVoice.Narrator;
        public static int Level { get; private set; }

        public static void UseVoice(StoryVoice voice) => Voice = voice;

        public static void EnterLevel(int level) => Level = level;

        public static string[] Lines()
        {
            string[] scripted = HintText.Lines(Voice, Level);
            // 接纯文本 AI 时，只改下面这一行，把 scripted 换成模型返回的句子。
            return scripted;
        }

        public static string FontName() => FontName(Voice);

        public static string FontName(StoryVoice voice)
        {
            switch (voice)
            {
                case StoryVoice.Narrator:
                default:
                    return "华文行楷";
            }
        }

        public static int FontSize(StoryVoice voice)
        {
            switch (voice)
            {
                case StoryVoice.Narrator:
                default:
                    return 32;
            }
        }
    }
}
