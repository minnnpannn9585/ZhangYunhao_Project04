using UnityEngine;

namespace Platformer.Player
{
    /// <summary>
    /// 脚边的触发器。碰到实体碰撞体就算着地，离开才算离地。
    /// 和参考项目里的 groundcheck 一样，用进入、停留、离开，而不是射线。
    /// </summary>
    public class GroundCheck : MonoBehaviour
    {
        StarterAssets.ThirdPersonController player;

        void Awake()
        {
            player = GetComponentInParent<StarterAssets.ThirdPersonController>();
        }

        void FixedUpdate()
        {
            Collider[] hits = Physics.OverlapSphere(transform.position, 0.36f, ~0, QueryTriggerInteraction.Ignore);
            bool grounded = false;
            for (int i = 0; i < hits.Length; i++)
            {
                if (!Counts(hits[i])) continue;
                grounded = true;
                break;
            }
            player.Grounded = grounded;
        }

        bool Counts(Collider other)
        {
            if (other.isTrigger) return false;
            if (other.transform == player.transform || other.transform.IsChildOf(player.transform)) return false;
            return true;
        }
    }
}
