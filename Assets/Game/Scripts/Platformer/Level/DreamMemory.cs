using System.Collections.Generic;
using UnityEngine;

namespace Platformer.Level
{
    /// <summary>
    /// 换场景后仍留着的进度。只负责记住，不决定谜题怎么解。
    /// </summary>
    public static class DreamMemory
    {
        static readonly Dictionary<string, Vector3> positions = new Dictionary<string, Vector3>();
        static readonly HashSet<string> openedDoors = new HashSet<string>();
        static readonly HashSet<string> solved = new HashSet<string>();

        public static int NewPortalsOpened => openedDoors.Count;
        public static int Level1ObeyedCount { get; private set; }
        public static bool Victory;

        public static void CountLevel1Obeyed() => Level1ObeyedCount++;
        public static int CardPieces { get; private set; }
        public static int Emotion { get; private set; }
        public static readonly bool[] Diary = new bool[4];

        public static void ClearPositions() => positions.Clear();

        public static void RememberPosition(string scene, Vector3 position) => positions[scene] = position;

        public static bool HasPosition(string scene) => positions.ContainsKey(scene);

        public static Vector3 Position(string scene) => positions[scene];

        public static void MarkSolved(string scene) => solved.Add(scene);

        public static bool IsSolved(string scene) => solved.Contains(scene);

        public static void AddCardPiece() => CardPieces++;

        public static void SetEmotion(int value) => Emotion = value;

        public static void UnlockDiary(int index) => Diary[index] = true;

        /// <summary>第一次打开这条门才计入「新的传送门」。已解开的关卡再走不计数。</summary>
        public static bool OpenDoor(string fromScene, string toScene)
        {
            if (solved.Contains(fromScene)) return false;
            return openedDoors.Add(fromScene + ">" + toScene);
        }
    }
}
