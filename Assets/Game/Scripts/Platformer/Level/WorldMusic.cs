using Platformer.Dialogue;
using UnityEngine;

namespace Platformer.Level
{
    /// <summary>
    /// 表世界和里世界各一条循环配乐。第一人称打开的那一帧立刻换成里世界，关掉立刻换回。
    /// </summary>
    [DefaultExecutionOrder(80)]
    public class WorldMusic : MonoBehaviour
    {
        public static bool Inner;

        AudioSource source;
        AudioClip surface;
        AudioClip inner;
        bool playingInner;

        void Awake()
        {
            if (StorySession.Level != 4)
            {
                enabled = false;
                return;
            }
            Inner = true;
            enabled = false;
        }

        void Update()
        {
            if (Inner == playingInner) return;
            Play(Inner);
        }

        void OnDestroy()
        {
            Inner = false;
        }

        void Play(bool innerWorld)
        {
            if (source == null) return;
            playingInner = innerWorld;
            source.clip = innerWorld ? inner : surface;
            source.Play();
        }
    }
}
