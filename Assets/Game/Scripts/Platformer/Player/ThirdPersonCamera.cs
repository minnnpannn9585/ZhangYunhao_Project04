using UnityEngine;
using Platformer.Core;

namespace Platformer.Player
{
    /// <summary>
    /// 跟着角色走。鼠标可以转头，但相机碰到墙会停在墙外，不会穿进模型里。
    /// </summary>
    public class ThirdPersonCamera : MonoBehaviour
    {
        [SerializeField] private Transform target;
        [SerializeField] private float distance = 3.2f;
        [SerializeField] private float height = 1.5f;
        [SerializeField] private float mouseSensitivity = 2f;
        [SerializeField] private float minimumPitch = -25f;
        [SerializeField] private float maximumPitch = 65f;

        private float yaw;
        private float pitch = 15f;
        Transform ignoreRoot;
        float savedNear = 0.3f;
        float savedFar = 1000f;
        bool nearSaved;
        bool farSaved;

        public void SetFraming(float newDistance, float newHeight)
        {
            distance = newDistance;
            height = newHeight;
        }

        public void SetClipIgnore(Transform root)
        {
            ignoreRoot = root;
        }

        public void SetNearClip(float near)
        {
            Camera cam = GetComponent<Camera>();
            if (cam == null) return;
            if (!nearSaved)
            {
                savedNear = cam.nearClipPlane;
                nearSaved = true;
            }
            cam.nearClipPlane = near;
        }

        public void RestoreNearClip()
        {
            Camera cam = GetComponent<Camera>();
            if (cam == null || !nearSaved) return;
            cam.nearClipPlane = savedNear;
        }

        public void SetFarClip(float far)
        {
            Camera cam = GetComponent<Camera>();
            if (cam == null) return;
            if (!farSaved)
            {
                savedFar = cam.farClipPlane;
                farSaved = true;
            }
            cam.farClipPlane = far;
        }

        public void RestoreFarClip()
        {
            Camera cam = GetComponent<Camera>();
            if (cam == null || !farSaved) return;
            cam.farClipPlane = savedFar;
        }

        public void SetTarget(Transform newTarget)
        {
            if (newTarget == target) return;
            target = newTarget;
            if (target == null) return;
            yaw = target.eulerAngles.y;
            pitch = 15f;
        }

        public static float FacingYaw()
        {
            Transform cam = Camera.main != null ? Camera.main.transform : null;
            if (cam == null) return 0f;
            Vector3 flat = cam.forward;
            flat.y = 0f;
            if (flat.sqrMagnitude < 0.01f)
            {
                flat = cam.up;
                flat.y = 0f;
            }
            if (flat.sqrMagnitude < 0.01f) return 0f;
            float yaw = Quaternion.LookRotation(flat).eulerAngles.y;
            return Mathf.Round(yaw / 90f) * 90f;
        }

        private void Start()
        {
            if (target == null)
            {
                GameObject player = GameObject.FindGameObjectWithTag("Player");
                if (player != null) target = player.transform;
            }

            yaw = target != null ? target.eulerAngles.y : transform.eulerAngles.y;
        }

        private void LateUpdate()
        {
            bool uiIsOpen = GameplayInputGate.IsLocked;
            Cursor.lockState = uiIsOpen ? CursorLockMode.None : CursorLockMode.Locked;
            Cursor.visible = uiIsOpen;

            if (target == null) return;

            if (!uiIsOpen)
            {
                yaw += Input.GetAxis("Mouse X") * mouseSensitivity;
                pitch -= Input.GetAxis("Mouse Y") * mouseSensitivity;
                pitch = Mathf.Clamp(pitch, minimumPitch, maximumPitch);
            }

            Quaternion rotation = Quaternion.Euler(pitch, yaw, 0f);
            Vector3 focusPoint = target.position + Vector3.up * height;
            Vector3 desired = focusPoint - rotation * Vector3.forward * distance;
            Vector3 offset = desired - focusPoint;
            float length = offset.magnitude;
            if (length > 0.05f)
            {
                Vector3 direction = offset / length;
                RaycastHit[] hits = Physics.RaycastAll(focusPoint, direction, length, ~0, QueryTriggerInteraction.Ignore);
                float nearest = length;
                foreach (RaycastHit hit in hits)
                {
                    if (hit.transform == target || hit.transform.IsChildOf(target)) continue;
                    if (ignoreRoot != null && (hit.transform == ignoreRoot || hit.transform.IsChildOf(ignoreRoot))) continue;
                    if (hit.distance < nearest) nearest = hit.distance;
                }
                if (nearest < length)
                    desired = focusPoint + direction * Mathf.Max(0.35f, nearest - 0.25f);
            }

            transform.SetPositionAndRotation(desired, rotation);
        }
    }
}
