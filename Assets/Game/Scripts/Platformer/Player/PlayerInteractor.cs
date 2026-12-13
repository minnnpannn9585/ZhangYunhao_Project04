using UnityEngine;
using Platformer.Interaction;

namespace Platformer.Player
{
    /// <summary>
    /// Finds the nearest 3D interactable when the player presses the interaction key.
    /// A short overlap query is easier to configure than a second trigger collider.
    /// </summary>
    public class PlayerInteractor : MonoBehaviour
    {
        private const float Reach = 1f;
        [SerializeField] private LayerMask interactionLayers = ~0;

        public static bool UsedInteractThisFrame { get; private set; }

        private void LateUpdate()
        {
            UsedInteractThisFrame = false;
        }

        public void InteractWithNearest()
        {
            Collider[] nearby = Physics.OverlapSphere(
                transform.position,
                Reach,
                interactionLayers,
                QueryTriggerInteraction.Collide);

            IInteractable nearest = null;
            float nearestDistance = float.MaxValue;

            foreach (Collider nearbyCollider in nearby)
            {
                IInteractable candidate = nearbyCollider.GetComponentInParent<IInteractable>();
                if (candidate == null) continue;

                float distance = (nearbyCollider.ClosestPoint(transform.position) - transform.position).sqrMagnitude;
                if (distance >= nearestDistance) continue;

                nearest = candidate;
                nearestDistance = distance;
            }

            if (nearest == null) return;
            UsedInteractThisFrame = true;
            nearest.Interact(gameObject);
        }

        private void OnDrawGizmosSelected()
        {
            Gizmos.color = Color.yellow;
            Gizmos.DrawWireSphere(transform.position, Reach);
        }
    }
}
