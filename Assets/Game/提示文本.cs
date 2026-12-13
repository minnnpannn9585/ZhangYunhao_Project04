// 旁白句子写在这里。一句一行。关卡内容待填，不要把剧情写进其它脚本。

namespace Platformer.Dialogue
{
    public static class HintText
    {
        public static string[] Lines(StoryVoice voice, int level)
        {
            if (voice != StoryVoice.Narrator) return System.Array.Empty<string>();
            if (level <= 0) return NarratorLevel0;
            if (level == 1) return NarratorLevel1;
            if (level == 2) return Level2Open;
            if (level == 3) return NarratorLevel3;
            if (level == 4) return NarratorLevel4;
            return System.Array.Empty<string>();
        }

        public static readonly string[] NarratorLevel0 = System.Array.Empty<string>();
        public static readonly string[] NarratorLevel1 = System.Array.Empty<string>();
        public static readonly string[] Level2Open =
        {
            "Hah. A little better.",
            "The dream is falling apart, layer by layer.",
            "Learn a few tricks. Let's get out of here.",
            "The farther down you go, the better the chance of getting out.",
            "Good. Now I'll teach you.",
        };

        public static readonly string[] Level2Teach =
        {
            "Last dream you were standing on the breath key, right?",
            "So you can keep breathing.",
            "You can also press Enter to pick up a key's function.",
            "Then walk to an empty key and put it down.",
            "You've got it. Put the platforms back.",
            "Let's go to the next dream.",
        };

        public static readonly string[] Level2Piece =
        {
            "First",
            "2awa",
            "3ovo",
            "4num",
            "5omo",
            "6ava",
            "7",
            "8",
        };

        public static readonly string Level2Ready = "Press R";

        public static readonly string[] Level3BeforeJump =
        {
            "You can see what I'm saying, right?",
            "Sorry to trouble you. I'm not in great shape.",
            "Without your help, I don't know if I could have made it here.",
            "Sigh.",
            "You noticed, didn't you.",
        };

        public static readonly string Level3Jump = "This is me.";

        public static readonly string[] Level3AfterJump =
        {
            "Thank you.",
            "There's not much time. Listen. I need you to be my eyes and reach the room in the maze. That's all. Simple, right?",
            "Right. I can handle these myself.",
            "It's a bit of a hassle, isn't it?",
            "I could actually do this myself.",
        };

        public static readonly string[] Level3Inside =
        {
            "Oh no. This place has a ceiling.",
            "Here. You can look through my eyes too.",
        };

        public static readonly string Level3PressEyes = "Press Z";
        public static readonly string Level3Steps = "Left ";
        public static readonly string Level3Ready = "Press R";
        public static readonly string[] NarratorLevel3 = Level3BeforeJump;
        public static readonly string[] NarratorLevel4 = { "hdsjdhjkshdjklh" };
        public static readonly string Level4Thanks = "Thanks";
        public static readonly string Level4Victory = "Victory";
    }
}
