using System.Collections;
using Platformer.Dialogue;
using Platformer.KeyBinding;
using Platformer.Level;
using UnityEngine;
using UnityEngine.UI;

namespace Platformer.Player
{
    /// <summary>
    /// 小方块踩在呼吸键上就循环播放吸气和呼气。
    /// 否则每按一次呼吸键，把这两段连着播完。
    /// 声音停了以后，屏幕在 10 秒内变黑，速度和跳跃降到 0，然后回到关卡 0 开场。
    /// 人掉到场景下面时也会变黑，接上同一段开场。
    /// </summary>
    public class BreathBody : MonoBehaviour
    {
        public static float SpeedScale = 1f;
        public static float JumpScale = 1f;
        public static bool PauseSuffocation;

        const float SuffocateSeconds = 10f;
        const float FallY = -4f;
        const float FallFadeSeconds = 1.5f;

        AudioSource source;
        AudioClip inhale;
        AudioClip exhale;
        AudioClip reverseInhale;
        AudioClip reverseExhale;
        Image black;
        Coroutine cycle;
        float quiet;
        float fallTime;
        bool playing;
        bool ended;

        void Awake()
        {
            inhale = Resources.Load<AudioClip>("Breath/Inhale");
            exhale = Resources.Load<AudioClip>("Breath/Exhale");
            reverseInhale = Resources.Load<AudioClip>("Breath/ReverseInhale");
            reverseExhale = Resources.Load<AudioClip>("Breath/ReverseExhale");
            if (StorySession.Level == 4 && (reverseInhale == null || reverseExhale == null))
                throw new System.InvalidOperationException("倒放呼吸没有导入。需要 ReverseInhale.wav 和 ReverseExhale.wav。");
            if (inhale == null || exhale == null)
                throw new System.InvalidOperationException("呼吸音频没有导入。需要 Assets/Game/Resources/Breath/Inhale.wav 和 Exhale.wav。");
            source = gameObject.AddComponent<AudioSource>();
            source.playOnAwake = false;
            BuildBlack();
        }

        void OnDestroy()
        {
            SpeedScale = 1f;
            JumpScale = 1f;
        }

        void LateUpdate()
        {
            if (ended || StorySession.Level == 0) return;
            KeyBindingManager brain = KeyBindingManager.Instance;
            if (brain.BreathAuto && StorySession.Level != 3)
            {
                if (!playing) cycle = StartCoroutine(PlayPair(true));
            }
            else if (brain.BreathPressed && !playing)
            {
                cycle = StartCoroutine(PlayPair(false));
            }

            if (playing || PauseSuffocation) quiet = 0f;
            else quiet += Time.deltaTime;

            if (transform.position.y < FallY) fallTime += Time.deltaTime;
            else fallTime = 0f;

            float remain = Mathf.Clamp01(1f - quiet / SuffocateSeconds);
            SpeedScale = remain;
            JumpScale = remain;
            float dark = Mathf.Max(quiet / SuffocateSeconds, fallTime / FallFadeSeconds);
            Color shade = black.color;
            shade.a = Mathf.Clamp01(dark);
            black.color = shade;
            if (quiet >= SuffocateSeconds || fallTime >= FallFadeSeconds) ReturnToOpening();
        }

        public void PlayGasp()
        {
            if (playing) return;
            cycle = StartCoroutine(PlayPair(false));
        }

        IEnumerator PlayPair(bool loop)
        {
            playing = true;
            bool reversed = StorySession.Level == 4 && Platformer.Level.WorldMusic.Inner;
            AudioClip first = reversed ? reverseExhale : inhale;
            AudioClip second = reversed ? reverseInhale : exhale;
            do
            {
                source.clip = first;
                source.Play();
                yield return new WaitForSeconds(first.length);
                source.clip = second;
                source.Play();
                yield return new WaitForSeconds(second.length);
            }
            while (loop && KeyBindingManager.Instance.BreathAuto);
            playing = false;
        }

        void BuildBlack()
        {
            Canvas canvas = FindObjectOfType<Canvas>();
            GameObject panel = new GameObject("BreathBlack", typeof(RectTransform), typeof(Image));
            panel.transform.SetParent(canvas.transform, false);
            RectTransform rect = panel.GetComponent<RectTransform>();
            rect.anchorMin = Vector2.zero;
            rect.anchorMax = Vector2.one;
            rect.offsetMin = Vector2.zero;
            rect.offsetMax = Vector2.zero;
            black = panel.GetComponent<Image>();
            black.color = new Color(0f, 0f, 0f, 0f);
            black.raycastTarget = false;
        }

        void ReturnToOpening()
        {
            if (ended) return;
            ended = true;
            if (cycle != null) StopCoroutine(cycle);
            source.Stop();
            black.color = Color.black;
            black.transform.SetAsLastSibling();
            DreamPortal.Load("Level0");
        }
    }
}
