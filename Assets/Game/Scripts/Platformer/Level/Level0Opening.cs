using System.Collections;
using Platformer.Dialogue;
using Platformer.KeyBinding;
using Platformer.Player;
using StarterAssets;
using UnityEngine;
using UnityEngine.UI;

namespace Platformer.Level
{
    /// <summary>
    /// 关卡 0 只有这一段第一人称。移动、跳跃、键盘、眨眼都不在这里发生。
    /// 用场景里名叫 Level0 的那间小屋，不再另建一间。
    /// </summary>
    public class Level0Opening : MonoBehaviour
    {
        Camera eyes;
        Light roomLight;
        Transform room;
        Transform bed;
        GameObject darkness;
        Image darknessImage;
        GameObject sleepPrompt;
        AudioSource clickSource;
        bool waitingForSleep;

        void Awake()
        {
            bool victory = DreamMemory.Victory;
            DreamMemory.Victory = false;
            KeyBindingManager.Instance.ResetToInitial();
            if (victory) ShowVictory();
            BreathBody.SpeedScale = 1f;
            BreathBody.JumpScale = 1f;
            DreamMemory.ClearPositions();
            Time.timeScale = 1f;

            GameObject player = GameObject.FindGameObjectWithTag("Player");
            ThirdPersonController control = player.GetComponent<ThirdPersonController>();
            Rigidbody body = control.Body;
            control.enabled = false;
            body.velocity = Vector3.zero;
            body.useGravity = false;
            body.isKinematic = true;
            foreach (Renderer renderer in player.GetComponentsInChildren<Renderer>())
                renderer.enabled = false;

            Camera.main.GetComponent<ThirdPersonCamera>().enabled = false;
            foreach (DreamPortal portal in FindObjectsOfType<DreamPortal>())
                portal.enabled = false;
        }

        void Start()
        {
            eyes = Camera.main;
            room = GameObject.Find("Level0").transform;
            bed = GameObject.Find("Bed").transform;
            roomLight = GameObject.Find("RoomFill").GetComponent<Light>();
            roomLight.intensity = 0f;
            foreach (Light light in FindObjectsOfType<Light>())
            {
                if (light.type == LightType.Directional) light.intensity = 0f;
            }
            RenderSettings.ambientMode = UnityEngine.Rendering.AmbientMode.Flat;
            RenderSettings.ambientLight = new Color(0.02f, 0.015f, 0.012f);
            BuildDarkness();
            BuildClick();
            eyes.transform.SetPositionAndRotation(room.TransformPoint(new Vector3(4f, 0.2f, 2f)), Quaternion.Euler(78f, 0f, 0f));
            StartCoroutine(ApproachBed());
        }

        void ShowVictory()
        {
            GameObject box = new GameObject("胜利", typeof(RectTransform), typeof(Image));
            box.transform.SetParent(FindObjectOfType<Canvas>().transform, false);
            RectTransform rect = box.GetComponent<RectTransform>();
            rect.anchorMin = rect.anchorMax = new Vector2(0.5f, 0.5f);
            rect.sizeDelta = new Vector2(800f, 200f);
            box.GetComponent<Image>().color = Color.white;
            box.GetComponent<Image>().raycastTarget = false;
            Text label = new GameObject("Label", typeof(RectTransform)).AddComponent<Text>();
            label.transform.SetParent(box.transform, false);
            RectTransform labelRect = label.rectTransform;
            labelRect.anchorMin = Vector2.zero;
            labelRect.anchorMax = Vector2.one;
            labelRect.offsetMin = Vector2.zero;
            labelRect.offsetMax = Vector2.zero;
            label.font = DialogueUIController.PrintFont();
            label.fontSize = 72;
            label.alignment = TextAnchor.MiddleCenter;
            label.color = new Color(0.08f, 0.08f, 0.1f);
            label.raycastTarget = false;
            label.text = HintText.Level4Victory;
        }

        void Update()
        {
            Cursor.lockState = CursorLockMode.None;
            Cursor.visible = true;
            if (!waitingForSleep || !Input.GetKeyDown(KeyCode.R)) return;
            waitingForSleep = false;
            StartCoroutine(FallAsleep());
        }

        IEnumerator ApproachBed()
        {
            yield return new WaitForSeconds(1f);
            clickSource.Play();
            roomLight.intensity = 2.4f;
            yield return Fade(1f, 0f, 0.45f);

            Vector3 standing = room.TransformPoint(new Vector3(4f, 1.6f, 2f));
            yield return MoveEyes(standing, Quaternion.Euler(12f, 0f, 0f), 1.6f);

            Vector3 besideBed = bed.position + new Vector3(0f, 1.2f, -1.6f);
            Quaternion towardBed = Quaternion.LookRotation(bed.position + Vector3.up * 0.3f - besideBed);
            yield return MoveEyes(eyes.transform.position, towardBed, 1.3f);
            yield return MoveEyes(besideBed, Quaternion.LookRotation(bed.position - besideBed), 2f);

            DialogueUIController.Instance.Open(
                new[] { "Mm... so sleepy. It's time to sleep." },
                this,
                ShowSleepPrompt);
        }

        void ShowSleepPrompt()
        {
            sleepPrompt.SetActive(true);
            sleepPrompt.transform.SetAsLastSibling();
            waitingForSleep = true;
        }

        IEnumerator FallAsleep()
        {
            Vector3 ontoBed = bed.position + new Vector3(0f, 0.35f, -0.15f);
            Quaternion lookingDown = Quaternion.LookRotation(bed.position - ontoBed);
            yield return MoveEyes(ontoBed, lookingDown, 2.2f);
            yield return Fade(darknessImage.color.a, 1f, 0.6f);
            DreamPortal.Load("Level1");
        }

        IEnumerator MoveEyes(Vector3 position, Quaternion rotation, float seconds)
        {
            Vector3 startPosition = eyes.transform.position;
            Quaternion startRotation = eyes.transform.rotation;
            float time = 0f;
            while (time < seconds)
            {
                time += Time.deltaTime;
                float t = Mathf.SmoothStep(0f, 1f, time / seconds);
                eyes.transform.SetPositionAndRotation(
                    Vector3.Lerp(startPosition, position, t),
                    Quaternion.Slerp(startRotation, rotation, t));
                yield return null;
            }
            eyes.transform.SetPositionAndRotation(position, rotation);
        }

        IEnumerator Fade(float from, float to, float seconds)
        {
            float time = 0f;
            Color color = Color.black;
            while (time < seconds)
            {
                time += Time.deltaTime;
                color.a = Mathf.Lerp(from, to, time / seconds);
                darknessImage.color = color;
                yield return null;
            }
            color.a = to;
            darknessImage.color = color;
        }

        void BuildSleepPrompt(Transform parent)
        {
            sleepPrompt = new GameObject("SleepPrompt", typeof(RectTransform), typeof(Image));
            sleepPrompt.transform.SetParent(parent, false);
            RectTransform rect = sleepPrompt.GetComponent<RectTransform>();
            rect.anchorMin = new Vector2(0.5f, 0f);
            rect.anchorMax = new Vector2(0.5f, 0f);
            rect.pivot = new Vector2(0.5f, 0f);
            rect.anchoredPosition = new Vector2(0f, 36f);
            rect.sizeDelta = new Vector2(520f, 150f);
            Image background = sleepPrompt.GetComponent<Image>();
            background.color = Color.white;
            background.raycastTarget = false;
            Text label = new GameObject("Label", typeof(RectTransform)).AddComponent<Text>();
            label.transform.SetParent(sleepPrompt.transform, false);
            RectTransform labelRect = label.rectTransform;
            labelRect.anchorMin = Vector2.zero;
            labelRect.anchorMax = Vector2.one;
            labelRect.offsetMin = new Vector2(12f, 8f);
            labelRect.offsetMax = new Vector2(-12f, -8f);
            label.font = DialogueUIController.PrintFont();
            label.fontSize = 72;
            label.alignment = TextAnchor.MiddleCenter;
            label.color = new Color(0.08f, 0.08f, 0.1f);
            label.raycastTarget = false;
            label.text = "R";
            sleepPrompt.SetActive(false);
        }

        void BuildDarkness()
        {
            Canvas canvas = FindObjectOfType<Canvas>();
            darkness = new GameObject("Level0Darkness", typeof(RectTransform), typeof(Image));
            darkness.transform.SetParent(canvas.transform, false);
            RectTransform rect = darkness.GetComponent<RectTransform>();
            rect.anchorMin = Vector2.zero;
            rect.anchorMax = Vector2.one;
            rect.offsetMin = Vector2.zero;
            rect.offsetMax = Vector2.zero;
            darknessImage = darkness.GetComponent<Image>();
            darknessImage.color = Color.black;
            darknessImage.raycastTarget = false;
            darkness.transform.SetAsLastSibling();
            BuildSleepPrompt(canvas.transform);
        }

        void BuildClick()
        {
            clickSource = gameObject.AddComponent<AudioSource>();
            clickSource.playOnAwake = false;
            AudioClip clip = AudioClip.Create("SwitchClick", 2400, 1, 44100, false);
            float[] samples = new float[2400];
            for (int i = 0; i < samples.Length; i++)
            {
                float time = i / 44100f;
                samples[i] = Mathf.Sin(time * 1400f * Mathf.PI * 2f) * Mathf.Exp(-time * 55f);
            }
            clip.SetData(samples, 0);
            clickSource.clip = clip;
        }
    }
}
