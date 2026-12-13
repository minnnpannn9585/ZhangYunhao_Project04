using Platformer.Dialogue;
using UnityEngine;

namespace Platformer.KeyBinding
{
    /// <summary>
    /// 27 个键各响一次钢琴音。从低到高：空格，下一排从左到右，中排，上排。
    /// 按下去响一声，按住不重复。暂时只在电子游戏三里响。关卡 0 不响。
    /// </summary>
    public class PianoKeys : MonoBehaviour
    {
        const string ProjectThree = "ZhangYunhao_Project04";
        static readonly KeyCode[] Keys =
        {
            KeyCode.Space,
            KeyCode.Z, KeyCode.X, KeyCode.C, KeyCode.V, KeyCode.B, KeyCode.N, KeyCode.M,
            KeyCode.A, KeyCode.S, KeyCode.D, KeyCode.F, KeyCode.G, KeyCode.H, KeyCode.J, KeyCode.K, KeyCode.L,
            KeyCode.Q, KeyCode.W, KeyCode.E, KeyCode.R, KeyCode.T, KeyCode.Y, KeyCode.U, KeyCode.I, KeyCode.O, KeyCode.P,
        };

        AudioClip note;
        AudioSource[] voices;
        int next;

        void Awake()
        {
            note = Resources.Load<AudioClip>("Piano/Key");
            if (note == null)
                throw new System.InvalidOperationException("钢琴音没有导入。需要 Assets/Game/Resources/Piano/Key.wav。");
            voices = new AudioSource[8];
            for (int i = 0; i < voices.Length; i++)
            {
                voices[i] = gameObject.AddComponent<AudioSource>();
                voices[i].playOnAwake = false;
                voices[i].spatialBlend = 0f;
                voices[i].volume = 0.55f;
            }
        }

        void Update()
        {
            if (Application.productName != ProjectThree) return;
            if (StorySession.Level == 0) return;
            for (int i = 0; i < Keys.Length; i++)
            {
                if (!Input.GetKeyDown(Keys[i])) continue;
                if (KeyBindingManager.Instance.IsDead(Keys[i])) continue;
                AudioSource voice = voices[next];
                for (int v = 0; v < voices.Length; v++)
                {
                    if (voices[v].isPlaying) continue;
                    voice = voices[v];
                    break;
                }
                next = (next + 1) % voices.Length;
                voice.pitch = 0.5f * Mathf.Pow(2f, i / 12f);
                voice.PlayOneShot(note);
            }
        }
    }
}
