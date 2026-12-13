using UnityEngine;
using UnityEngine.SceneManagement;

namespace Platformer.Level
{
    /// <summary>占位传送门。走进去就加载目标场景。解谜完成后才出现的规则以后再接。</summary>
    public class DreamPortal : MonoBehaviour
    {
        [SerializeField] string targetScene;

        Collider player;
        bool inside;

        void Start()
        {
            player = GameObject.FindGameObjectWithTag("Player").GetComponent<Collider>();
        }

        void Update()
        {
            bool overlapping = GetComponent<Collider>().bounds.Intersects(player.bounds);
            if (!overlapping)
            {
                inside = false;
                return;
            }
            if (inside) return;
            inside = true;
            DreamMemory.RememberPosition(gameObject.scene.name, player.transform.position);
            DreamMemory.OpenDoor(gameObject.scene.name, targetScene);
            Load(targetScene);
        }

        public static void Load(string sceneName)
        {
            SceneManager.LoadScene(sceneName);
        }
    }
}
