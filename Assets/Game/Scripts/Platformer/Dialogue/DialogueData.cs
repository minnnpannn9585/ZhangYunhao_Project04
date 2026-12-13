using UnityEngine;

namespace Platformer.Dialogue
{
    /// <summary>
    /// NPC、告示牌、陷阱使用的句子。在 Project 窗口里改对应的 Dialogue 资产。
    /// 会改变关卡的逻辑不要写在这里，写在调用 GameplayDialogue.Play 的地方。
    /// </summary>
    [CreateAssetMenu(fileName = "DialogueData", menuName = "Platformer/Dialogue/Dialogue Data")]
    public class DialogueData : ScriptableObject
    {
        [SerializeField] private string speakerName;
        [SerializeField, TextArea(2, 4)] private string[] lines;

        public string SpeakerName => speakerName;
        public int LineCount => lines?.Length ?? 0;
        public string[] Lines => lines ?? System.Array.Empty<string>();

        public string GetLine(int index)
        {
            if (lines == null || index < 0 || index >= lines.Length) return string.Empty;
            return lines[index];
        }
    }
}
