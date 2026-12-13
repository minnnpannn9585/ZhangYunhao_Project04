using System.Collections.Generic;
using System.IO;
using UnityEngine;
using UnityEngine.UI;
using UnityEngine.Video;
using Platformer.Dialogue;
using Platformer.KeyBinding;

namespace Platformer.UI
{
    /// <summary>按真实键盘摆 27 个键。小方块标出当前踩住的键。眨眼时整屏播放加速动画。</summary>
    public class KeyboardGridUI : MonoBehaviour
    {
        GameObject root;
        GameObject blinkScreen;
        GameObject blackScreen;
        VideoPlayer blinkVideo;
        Image marker;
        readonly Dictionary<KeyCode, Text> labels = new Dictionary<KeyCode, Text>();
        readonly Dictionary<KeyCode, Image> icons = new Dictionary<KeyCode, Image>();
        readonly Dictionary<KeyCode, Image> letters = new Dictionary<KeyCode, Image>();
        Sprite up;
        Sprite down;
        Sprite left;
        Sprite right;
        Sprite jump;
        Sprite eye;
        Sprite heart;
        Sprite eyes;
        Image carryBox;
        Image carrySquare;
        Image carryIcon;

        public static Sprite HandForPrompt(string text)
        {
            return null;
        }

        public void SetVisible(bool visible)
        {
            if (root == null) Build();
            root.SetActive(visible);
            if (visible) Refresh();
        }

        public void SetBlackout(bool on)
        {
            if (blinkScreen == null) Build();
            if (StorySession.Level == 4)
            {
                blinkScreen.SetActive(false);
                blackScreen.SetActive(false);
                return;
            }
            bool video = on && KeyBindingManager.Instance.BlinkUsesVideo;
            bool black = on && !video;
            blackScreen.SetActive(black);
            if (black) blackScreen.transform.SetAsLastSibling();
            if (root != null && root.activeSelf) root.transform.SetAsLastSibling();
            if (blinkScreen.activeSelf == video) return;
            blinkScreen.SetActive(video);
            if (!video)
            {
                blinkVideo.Stop();
                return;
            }
            blinkScreen.transform.SetAsLastSibling();
            blinkVideo.time = 0;
            blinkVideo.Play();
        }

        public void ReplayBlink()
        {
            if (StorySession.Level == 4) return;
            if (blinkScreen == null) Build();
            blinkScreen.SetActive(true);
            blinkScreen.transform.SetAsLastSibling();
            blinkVideo.time = 0;
            blinkVideo.Play();
        }

        public void Refresh()
        {
            KeyBindingManager brain = KeyBindingManager.Instance;
            foreach (KeyBindingManager.Face face in brain.Faces())
            {
                bool corrupt = StorySession.Level == 4 && !Platformer.Level.Level4Flow.TextClear;
                if (corrupt)
                {
                    icons[face.key].enabled = false;
                    letters[face.key].enabled = false;
                    labels[face.key].enabled = false;
                    marker.enabled = false;
                    continue;
                }
                Sprite mark = MarkFor(brain, face.key);
                icons[face.key].sprite = mark;
                icons[face.key].enabled = mark != null;
                letters[face.key].enabled = false;
                labels[face.key].enabled = mark == null;
                if (labels[face.key].enabled)
                {
                    labels[face.key].text = face.key == KeyCode.Space ? "Space" : face.key.ToString();
                    labels[face.key].fontSize = face.key == KeyCode.Space ? 22 : 28;
                    if (labels[face.key].font != null)
                        labels[face.key].font.RequestCharactersInTexture(labels[face.key].text, labels[face.key].fontSize, labels[face.key].fontStyle);
                }
                marker.enabled = true;
                if (!face.cursor) continue;
                marker.rectTransform.anchoredPosition = face.position + new Vector2(face.size.x * 0.5f - 16f, face.size.y * 0.5f - 16f);
            }
            bool blank = StorySession.Level == 4 && !Platformer.Level.Level4Flow.TextClear;
            if (carryBox != null) carryBox.gameObject.SetActive(!blank);
            if (blank || carryIcon == null) return;
            Sprite carried = CarryMark(brain);
            carryIcon.sprite = carried;
            carryIcon.enabled = carried != null;
            carrySquare.enabled = carried == null;
        }

        void Build()
        {
            Font font = Dialogue.DialogueUIController.PrintFont();
            Canvas canvas = FindObjectOfType<Canvas>();

            blackScreen = new GameObject("BlinkBlack", typeof(RectTransform), typeof(Image));
            blackScreen.transform.SetParent(canvas.transform, false);
            RectTransform blackRect = blackScreen.GetComponent<RectTransform>();
            blackRect.anchorMin = Vector2.zero;
            blackRect.anchorMax = Vector2.one;
            blackRect.offsetMin = Vector2.zero;
            blackRect.offsetMax = Vector2.zero;
            Image blackImage = blackScreen.GetComponent<Image>();
            blackImage.color = Color.black;
            blackImage.raycastTarget = false;
            blackScreen.SetActive(false);

            blinkScreen = new GameObject("BlinkVideo", typeof(RectTransform), typeof(RawImage), typeof(VideoPlayer));
            blinkScreen.transform.SetParent(canvas.transform, false);
            RectTransform blinkRect = blinkScreen.GetComponent<RectTransform>();
            blinkRect.anchorMin = Vector2.zero;
            blinkRect.anchorMax = Vector2.one;
            blinkRect.offsetMin = Vector2.zero;
            blinkRect.offsetMax = Vector2.zero;
            RenderTexture picture = new RenderTexture(1280, 720, 0);
            RawImage image = blinkScreen.GetComponent<RawImage>();
            image.texture = picture;
            image.raycastTarget = false;
            blinkVideo = blinkScreen.GetComponent<VideoPlayer>();
            blinkVideo.url = new System.Uri(Path.Combine(Application.streamingAssetsPath, "死亡动画1.mp4")).AbsoluteUri;
            blinkVideo.renderMode = VideoRenderMode.RenderTexture;
            blinkVideo.targetTexture = picture;
            blinkVideo.playbackSpeed = 4f;
            blinkVideo.isLooping = false;
            blinkVideo.playOnAwake = false;
            blinkVideo.audioOutputMode = VideoAudioOutputMode.None;
            blinkScreen.SetActive(false);

            up = Resources.Load<Sprite>("Keyboard/Up");
            down = Resources.Load<Sprite>("Keyboard/Down");
            left = Resources.Load<Sprite>("Keyboard/Left");
            right = Resources.Load<Sprite>("Keyboard/Right");
            jump = Resources.Load<Sprite>("Keyboard/Jump");
            eye = Resources.Load<Sprite>("Keyboard/Eye");
            heart = Resources.Load<Sprite>("Keyboard/Heart");
            eyes = Resources.Load<Sprite>("Keyboard/Eyes");
            Sprite keySprite = Resources.Load<Sprite>("Keyboard/Key");
            Sprite frameSprite = Resources.Load<Sprite>("Keyboard/Frame");

            root = new GameObject("BrainPanel", typeof(RectTransform), typeof(Image));
            root.transform.SetParent(canvas.transform, false);
            RectTransform panel = root.GetComponent<RectTransform>();
            panel.anchorMin = panel.anchorMax = new Vector2(0.5f, 0.5f);
            panel.sizeDelta = new Vector2(1180f, 560f);
            root.GetComponent<Image>().color = Color.white;

            Image frame = NewImage("Frame", root.transform, Color.white);
            frame.sprite = frameSprite;
            RectTransform frameRect = frame.rectTransform;
            frameRect.anchorMin = Vector2.zero;
            frameRect.anchorMax = Vector2.one;
            frameRect.offsetMin = Vector2.zero;
            frameRect.offsetMax = Vector2.zero;

            foreach (KeyBindingManager.Face face in KeyBindingManager.Instance.Faces())
            {
                Image key = NewImage(face.key.ToString(), root.transform, Color.white);
                key.sprite = keySprite;
                RectTransform rect = key.rectTransform;
                rect.anchorMin = rect.anchorMax = new Vector2(0.5f, 0.5f);
                rect.sizeDelta = face.size;
                rect.anchoredPosition = face.position;
                labels[face.key] = NewText(key.transform, font, face.key == KeyCode.Space ? 22 : 28);
                labels[face.key].text = face.key == KeyCode.Space ? "Space" : face.key.ToString();
                Image letter = NewImage("Letter", key.transform, Color.white);
                letter.enabled = false;
                RectTransform letterRect = letter.rectTransform;
                letterRect.anchorMin = Vector2.zero;
                letterRect.anchorMax = Vector2.one;
                letterRect.offsetMin = new Vector2(10f, 6f);
                letterRect.offsetMax = new Vector2(-10f, -6f);
                letters[face.key] = letter;
                Image icon = NewImage("Icon", key.transform, Color.white);
                icon.preserveAspect = true;
                icon.enabled = false;
                RectTransform iconRect = icon.rectTransform;
                iconRect.anchorMin = Vector2.zero;
                iconRect.anchorMax = Vector2.one;
                iconRect.offsetMin = new Vector2(8f, 5f);
                iconRect.offsetMax = new Vector2(-8f, -5f);
                icons[face.key] = icon;
            }

            Sprite square = Resources.Load<Sprite>("Keyboard/Square");
            marker = NewImage("Cursor", root.transform, Color.white);
            marker.sprite = square;
            marker.preserveAspect = true;
            RectTransform markerRect = marker.rectTransform;
            markerRect.anchorMin = markerRect.anchorMax = new Vector2(0.5f, 0.5f);
            markerRect.sizeDelta = new Vector2(34f, 34f);

            carryBox = NewImage("CarryBox", root.transform, Color.white);
            carryBox.sprite = keySprite;
            RectTransform carryRect = carryBox.rectTransform;
            carryRect.anchorMin = carryRect.anchorMax = new Vector2(0.5f, 0.5f);
            carryRect.sizeDelta = new Vector2(120f, 72f);
            carryRect.anchoredPosition = new Vector2(0f, -214f);
            carrySquare = NewImage("CarrySquare", carryBox.transform, Color.white);
            carrySquare.sprite = square;
            carrySquare.preserveAspect = true;
            RectTransform squareRect = carrySquare.rectTransform;
            squareRect.anchorMin = Vector2.zero;
            squareRect.anchorMax = Vector2.one;
            squareRect.offsetMin = new Vector2(28f, 16f);
            squareRect.offsetMax = new Vector2(-28f, -16f);
            carryIcon = NewImage("CarryIcon", carryBox.transform, Color.white);
            carryIcon.preserveAspect = true;
            carryIcon.enabled = false;
            RectTransform carryIconRect = carryIcon.rectTransform;
            carryIconRect.anchorMin = Vector2.zero;
            carryIconRect.anchorMax = Vector2.one;
            carryIconRect.offsetMin = new Vector2(16f, 10f);
            carryIconRect.offsetMax = new Vector2(-16f, -10f);
        }

        Sprite CarryMark(KeyBindingManager brain)
        {
            if (brain.CarryingVerb == KeyBindingManager.Verb.Move && brain.CarryingAxis.y > 0f) return up;
            if (brain.CarryingVerb == KeyBindingManager.Verb.Move && brain.CarryingAxis.y < 0f) return down;
            if (brain.CarryingVerb == KeyBindingManager.Verb.Move && brain.CarryingAxis.x < 0f) return left;
            if (brain.CarryingVerb == KeyBindingManager.Verb.Move && brain.CarryingAxis.x > 0f) return right;
            if (brain.CarryingVerb == KeyBindingManager.Verb.Jump) return jump;
            if (brain.CarryingVerb == KeyBindingManager.Verb.Blink) return eye;
            if (brain.CarryingVerb == KeyBindingManager.Verb.Breath) return heart;
            if (brain.CarryingVerb == KeyBindingManager.Verb.Eyes) return eyes;
            return null;
        }

        Sprite MarkFor(KeyBindingManager brain, KeyCode key)
        {
            KeyBindingManager.Verb verb = brain.VerbOn(key);
            Vector2 axis = brain.AxisOn(key);
            if (verb == KeyBindingManager.Verb.Move && axis.y > 0f) return up;
            if (verb == KeyBindingManager.Verb.Move && axis.y < 0f) return down;
            if (verb == KeyBindingManager.Verb.Move && axis.x < 0f) return left;
            if (verb == KeyBindingManager.Verb.Move && axis.x > 0f) return right;
            if (verb == KeyBindingManager.Verb.Jump) return jump;
            if (verb == KeyBindingManager.Verb.Blink) return eye;
            if (verb == KeyBindingManager.Verb.Breath) return heart;
            if (verb == KeyBindingManager.Verb.Eyes) return eyes;
            return null;
        }

        static Image NewImage(string name, Transform parent, Color color)
        {
            GameObject go = new GameObject(name, typeof(RectTransform), typeof(Image));
            go.transform.SetParent(parent, false);
            Image image = go.GetComponent<Image>();
            image.color = color;
            image.raycastTarget = false;
            return image;
        }

        static Text NewText(Transform parent, Font font, int size)
        {
            GameObject go = new GameObject("Label", typeof(RectTransform));
            go.transform.SetParent(parent, false);
            RectTransform rect = go.GetComponent<RectTransform>();
            rect.anchorMin = Vector2.zero;
            rect.anchorMax = Vector2.one;
            rect.offsetMin = new Vector2(4f, 4f);
            rect.offsetMax = new Vector2(-4f, -4f);
            Text text = go.AddComponent<Text>();
            text.font = font;
            text.fontSize = size;
            text.alignment = TextAnchor.MiddleCenter;
            text.color = new Color(0.05f, 0.04f, 0.03f);
            text.horizontalOverflow = HorizontalWrapMode.Wrap;
            text.verticalOverflow = VerticalWrapMode.Overflow;
            text.raycastTarget = false;
            return text;
        }
    }
}
