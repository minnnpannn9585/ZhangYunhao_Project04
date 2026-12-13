using UnityEngine;

namespace Platformer.Player
{
    /// <summary>
    /// 会动的平台。运动学刚体，在 FixedUpdate 里用 MovePosition 走，站在上面的人会被带着走。
    /// </summary>
    public class KinematicMover : MonoBehaviour
    {
        Rigidbody body;
        Vector3 goal;
        Quaternion facing = Quaternion.identity;
        bool posed;

        public Vector3 Goal => goal;

        void Awake()
        {
            body = GetComponent<Rigidbody>();
            if (body == null) body = gameObject.AddComponent<Rigidbody>();
            body.isKinematic = true;
            body.useGravity = false;
            body.interpolation = RigidbodyInterpolation.None;
            goal = transform.position;
            facing = transform.rotation;
        }

        public void Pose(Vector3 position, Quaternion rotation)
        {
            goal = position;
            facing = rotation;
            posed = true;
        }

        void FixedUpdate()
        {
            if (!posed) return;
            body.position = goal;
            body.rotation = facing;
        }
    }
}
