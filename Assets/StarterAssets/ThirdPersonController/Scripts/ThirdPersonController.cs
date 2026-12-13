using UnityEngine;
using Platformer.Core;
using Platformer.KeyBinding;
using Platformer.Player;

namespace StarterAssets
{
    /// <summary>
    /// 用刚体速度移动，和参考项目一样：按住就写速度，松开水平速度归零，着地时把竖直速度设成起跳速度。
    /// 重力交给刚体。落地由脚下的 GroundCheck 触发器决定。
    /// </summary>
    public class ThirdPersonController : MonoBehaviour
    {
        [Header("Movement")]
        public float MoveSpeed = 4f;
        public float RotationSpeed = 12f;
        public float JumpHeight = 1.5f;
        public float Gravity = -15f;

        [Header("Ground Check")]
        public bool Grounded;

        [Header("Optional Footstep Audio")]
        public AudioClip LandingAudioClip;
        public AudioClip[] FootstepAudioClips;
        [Range(0f, 1f)] public float FootstepAudioVolume = 0.3f;

        private Rigidbody body;

        public Rigidbody Body
        {
            get
            {
                if (body == null) EnsureBody();
                return body;
            }
        }
        private PlayerInteractor interactor;
        private Animator animator;
        private Transform mainCamera;
        private Vector3 wish;
        private float yaw;
        private bool sustain;
        private bool jump;
        private bool cutRise;

        private readonly int speedId = Animator.StringToHash("Speed");
        private readonly int groundedId = Animator.StringToHash("Grounded");
        private readonly int jumpId = Animator.StringToHash("Jump");
        private readonly int freeFallId = Animator.StringToHash("FreeFall");
        private readonly int motionSpeedId = Animator.StringToHash("MotionSpeed");

        private void Awake()
        {
            Grounded = false;
            EnsureBody();
            interactor = GetComponent<PlayerInteractor>();
            animator = GetComponent<Animator>();
            if (animator != null) animator.applyRootMotion = false;
            mainCamera = Camera.main != null ? Camera.main.transform : null;
            Physics.gravity = new Vector3(0f, Gravity, 0f);
        }

        void EnsureBody()
        {
            CharacterController old = GetComponent<CharacterController>();
            CapsuleCollider capsule = GetComponent<CapsuleCollider>();
            if (capsule == null)
            {
                capsule = gameObject.AddComponent<CapsuleCollider>();
                capsule.height = old != null ? old.height : 1.8f;
                capsule.radius = old != null ? old.radius : 0.28f;
                capsule.center = old != null ? old.center : new Vector3(0f, 0.93f, 0f);
                capsule.direction = 1;
            }
            PhysicMaterial skin = new PhysicMaterial("Player");
            skin.dynamicFriction = 0.6f;
            skin.staticFriction = 0.6f;
            skin.bounciness = 0f;
            skin.frictionCombine = PhysicMaterialCombine.Average;
            skin.bounceCombine = PhysicMaterialCombine.Minimum;
            capsule.sharedMaterial = skin;
            if (old != null) DestroyImmediate(old);

            body = GetComponent<Rigidbody>();
            if (body == null) body = gameObject.AddComponent<Rigidbody>();
            body.mass = 1f;
            body.drag = 0f;
            body.angularDrag = 0.05f;
            body.useGravity = true;
            body.freezeRotation = true;
            body.interpolation = RigidbodyInterpolation.Interpolate;
            body.collisionDetectionMode = CollisionDetectionMode.Continuous;
            if (animator != null) animator.applyRootMotion = false;

            if (GetComponentInChildren<Platformer.Player.GroundCheck>() == null)
            {
                GameObject feet = new GameObject("GroundCheck");
                feet.transform.SetParent(transform, false);
                feet.transform.localPosition = new Vector3(0f, 0.02f, 0f);
                SphereCollider sensor = feet.AddComponent<SphereCollider>();
                sensor.isTrigger = true;
                sensor.radius = 0.32f;
                feet.AddComponent<Platformer.Player.GroundCheck>();
            }
        }

        private void Update()
        {
            if (mainCamera == null && Camera.main != null) mainCamera = Camera.main.transform;
            yaw = mainCamera != null ? FlatYaw(mainCamera) : transform.eulerAngles.y;

            KeyBindingManager.Motion motion = KeyBindingManager.Instance.Evaluate(Grounded, yaw);
            wish = motion.horizontal * (MoveSpeed * BreathBody.SpeedScale);
            sustain = motion.sustainUp;
            if (motion.jumpImpulse) jump = true;
            cutRise = motion.cutRise;

            if (!GameplayInputGate.IsLocked && Input.GetKeyDown(KeyCode.F))
                interactor.InteractWithNearest();

            UpdateAnimation(motion.horizontal.magnitude);
        }

        void FixedUpdate()
        {
            if (body.isKinematic) return;
            Vector3 velocity = body.velocity;
            velocity.x = wish.x;
            velocity.z = wish.z;
            float launch = Mathf.Sqrt(JumpHeight * 2f * Mathf.Abs(Physics.gravity.y)) * BreathBody.JumpScale;
            if (sustain) velocity.y = launch;
            else if (jump)
            {
                velocity.y = launch;
                jump = false;
            }
            if (cutRise && velocity.y > 0f) velocity.y = 0f;
            body.velocity = velocity;
            body.angularVelocity = Vector3.zero;
            if (wish.sqrMagnitude > 0.0001f)
            {
                float moveYaw = Mathf.Atan2(wish.x, wish.z) * Mathf.Rad2Deg;
                Quaternion face = Quaternion.Euler(0f, moveYaw, 0f);
                float turn = 1f - Mathf.Exp(-RotationSpeed * Time.fixedDeltaTime);
                body.rotation = Quaternion.Slerp(body.rotation, face, turn);
            }
        }

        static float FlatYaw(Transform cam)
        {
            Vector3 flat = cam.forward;
            flat.y = 0f;
            if (flat.sqrMagnitude < 0.01f)
            {
                flat = cam.up;
                flat.y = 0f;
            }
            if (flat.sqrMagnitude < 0.01f) return 0f;
            return Quaternion.LookRotation(flat).eulerAngles.y;
        }

        private void UpdateAnimation(float inputAmount)
        {
            if (animator == null) return;
            animator.SetFloat(speedId, inputAmount * MoveSpeed);
            animator.SetFloat(motionSpeedId, inputAmount);
            animator.SetBool(groundedId, Grounded);
            float rise = body != null ? body.velocity.y : 0f;
            animator.SetBool(jumpId, !Grounded && rise > 0f);
            animator.SetBool(freeFallId, !Grounded && rise < -2f);
        }

        private void OnFootstep(AnimationEvent animationEvent)
        {
            if (animationEvent.animatorClipInfo.weight < 0.5f ||
                FootstepAudioClips == null ||
                FootstepAudioClips.Length == 0) return;

            AudioClip clip = FootstepAudioClips[Random.Range(0, FootstepAudioClips.Length)];
            if (clip != null)
                AudioSource.PlayClipAtPoint(clip, transform.position, FootstepAudioVolume);
        }

        private void OnLand(AnimationEvent animationEvent)
        {
            if (animationEvent.animatorClipInfo.weight >= 0.5f && LandingAudioClip != null)
                AudioSource.PlayClipAtPoint(LandingAudioClip, transform.position, FootstepAudioVolume);
        }
    }
}