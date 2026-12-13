using Platformer.Core;
using Platformer.Dialogue;
using Platformer.Player;
using UnityEngine;

namespace Platformer.Level
{
    /// <summary>
    /// 放在每个关卡场景里，标明这是第几关。按下 Play 时旁白会用这一关的句子。
    /// </summary>
    public class LevelIndex : MonoBehaviour
    {
        [SerializeField] int index;

        void Awake()
        {
            GameplayInputGate.Reset();
            StorySession.EnterLevel(index);
            gameObject.AddComponent<WorldMusic>();
            if (index == 0) gameObject.AddComponent<Level0Opening>();
            else GameObject.FindGameObjectWithTag("Player").AddComponent<BreathBody>();
            if (index == 1) gameObject.AddComponent<Level1Flow>();
            if (index == 2) gameObject.AddComponent<Level2Flow>();
            if (index == 3) gameObject.AddComponent<Level3Flow>();
            if (index == 4) gameObject.AddComponent<Level4Flow>();
        }

        void Start()
        {
            if (index == 1 || index == 2 || index == 3 || index == 4) return;
            if (!DreamMemory.HasPosition(gameObject.scene.name)) return;
            GameObject player = GameObject.FindGameObjectWithTag("Player");
            Rigidbody body = player.GetComponent<StarterAssets.ThirdPersonController>().Body;
            body.velocity = Vector3.zero;
            body.position = DreamMemory.Position(gameObject.scene.name);
        }
    }
}
