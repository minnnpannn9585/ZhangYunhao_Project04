using System;
using UnityEngine;
using UnityEngine.UI;
using Platformer.Core;

namespace Platformer.Dialogue
{
    /// <summary>
    /// 底部对话框。用系统自带字体画字，加句子只需要往字符串数组里多写一行。
    /// </summary>
    [DefaultExecutionOrder(-50)]
    public class DialogueUIController : SingletonBehaviour<DialogueUIController>
    {
        [SerializeField] private Transform uiParent;
        [SerializeField] private Color boxColor = new Color(0f, 0f, 0f, 0.75f);

        private GameObject panel;
        private Text lineText;
        private Image lineArt;
        private string[] lines;
        private object source;
        private Action onClosed;
        private int pageIndex;
        private bool gateHeld;

        public bool IsOpen { get; private set; }
        public bool OpenedThisFrame { get; private set; }

        protected override void Awake()
        {
            base.Awake();
            Prepare();
        }

        protected override void OnEnable()
        {
            base.OnEnable();
            Prepare();
        }

        void Prepare()
        {
            if (Instance != this) return;
            if (panel == null)
            {
                BuildUI();
                panel.SetActive(false);
            }
            if (GetComponent<HintDialogue>() == null) gameObject.AddComponent<HintDialogue>();
            if (GetComponent<DialogueInput>() == null) gameObject.AddComponent<DialogueInput>();
        }

        private void LateUpdate() => OpenedThisFrame = false;

        public void Open(string[] lines, object source, Action onClosed, string fontName = null, int fontSize = 32)
        {
            if (lines == null || lines.Length == 0) return;
            if (IsOpen) Close();

            this.lines = lines;
            this.source = source;
            this.onClosed = onClosed;
            pageIndex = 0;
            ApplyFont(fontName, fontSize);
            ShowCurrent();
            panel.SetActive(true);
            IsOpen = true;
            OpenedThisFrame = true;

            if (!gateHeld)
            {
                GameplayInputGate.Push();
                gateHeld = true;
            }
        }

        public bool Next()
        {
            if (!IsOpen || pageIndex + 1 >= lines.Length) return false;
            pageIndex++;
            ShowCurrent();
            return true;
        }

        public void Previous()
        {
            if (!IsOpen || pageIndex == 0) return;
            pageIndex--;
            ShowCurrent();
        }

        public void Close()
        {
            if (!IsOpen) return;
            panel.SetActive(false);
            IsOpen = false;
            lines = null;
            source = null;
            if (gateHeld)
            {
                GameplayInputGate.Pop();
                gateHeld = false;
            }

            var callback = onClosed;
            onClosed = null;
            callback?.Invoke();
        }

        public void CloseIfSource(object source)
        {
            if (IsOpen && this.source == source) Close();
        }

        private void ShowCurrent()
        {
            string raw = lines[pageIndex];
            bool corrupt = StorySession.Level == 4 && !Platformer.Level.Level4Flow.TextClear;
            string shown = corrupt ? Platformer.Level.Level4Flow.Corrupt(raw) : raw;
            if (lineArt != null) lineArt.enabled = false;
            lineText.enabled = true;
            lineText.text = shown;
            if (lineText.font != null)
                lineText.font.RequestCharactersInTexture(lineText.text, lineText.fontSize, lineText.fontStyle);
        }

        public static Font PrintFont()
        {
            if (fonts.TryGetValue("Arial", out Font cached) && cached != null) return cached;
            Font font = Font.CreateDynamicFontFromOSFont(new[] { "Arial", "Microsoft YaHei", "微软雅黑" }, 32);
            if (font == null) font = ChineseFont();
            fonts["Arial"] = font;
            return font;
        }

        public static Font ChineseFont()
        {
            if (fonts.TryGetValue("Microsoft YaHei", out Font cached) && cached != null) return cached;
            Font font = Font.CreateDynamicFontFromOSFont(
                new[] { "Microsoft YaHei", "微软雅黑", "SimHei", "黑体", "SimSun", "NSimSun", "DengXian", "等线" }, 32);
            if (font == null)
                throw new System.InvalidOperationException("系统里没有可用的中文字体。");
            fonts["Microsoft YaHei"] = font;
            return font;
        }

        static readonly System.Collections.Generic.Dictionary<string, Font> fonts =
            new System.Collections.Generic.Dictionary<string, Font>();

        void ApplyFont(string preferred, int size)
        {
            if (lineText == null) return;
            lineText.fontSize = size;
            if (string.IsNullOrEmpty(preferred)) preferred = "Arial";
            if (!fonts.TryGetValue(preferred, out Font font) || font == null)
            {
                font = Font.CreateDynamicFontFromOSFont(
                    new[] { "Arial", "Microsoft YaHei", "微软雅黑", preferred }, 32);
                fonts[preferred] = font;
            }
            if (font != null) lineText.font = font;
        }

        private void BuildUI()
        {
            var canvas = FindObjectOfType<Canvas>().transform;
            panel = new GameObject("DialoguePanel", typeof(RectTransform), typeof(Image));
            panel.transform.SetParent(canvas, false);

            var panelRect = panel.GetComponent<RectTransform>();
            panelRect.anchorMin = new Vector2(0.5f, 0f);
            panelRect.anchorMax = new Vector2(0.5f, 0f);
            panelRect.pivot = new Vector2(0.5f, 0f);
            panelRect.sizeDelta = new Vector2(980f, 358f);
            panelRect.anchoredPosition = new Vector2(0f, 18f);
            Image panelImage = panel.GetComponent<Image>();
            panelImage.sprite = null;
            panelImage.color = Color.white;
            Image frame = new GameObject("Frame", typeof(RectTransform), typeof(Image)).GetComponent<Image>();
            frame.transform.SetParent(panel.transform, false);
            RectTransform frameRect = frame.rectTransform;
            frameRect.anchorMin = Vector2.zero;
            frameRect.anchorMax = Vector2.one;
            frameRect.offsetMin = Vector2.zero;
            frameRect.offsetMax = Vector2.zero;
            frame.sprite = Resources.Load<Sprite>("Dialogue/Box");
            frame.color = Color.white;
            frame.preserveAspect = true;
            frame.raycastTarget = false;

            var page = new GameObject("Line", typeof(RectTransform));
            page.transform.SetParent(panel.transform, false);
            var rect = page.GetComponent<RectTransform>();
            rect.anchorMin = Vector2.zero;
            rect.anchorMax = Vector2.one;
            rect.offsetMin = new Vector2(48f, 28f);
            rect.offsetMax = new Vector2(-36f, -108f);
            lineText = page.AddComponent<Text>();
            lineText.font = PrintFont();
            lineText.fontSize = 30;
            lineText.color = new Color(0.05f, 0.04f, 0.03f);
            GameObject art = new GameObject("LineArt", typeof(RectTransform), typeof(Image));
            art.transform.SetParent(panel.transform, false);
            RectTransform artRect = art.GetComponent<RectTransform>();
            artRect.anchorMin = Vector2.zero;
            artRect.anchorMax = Vector2.one;
            artRect.offsetMin = new Vector2(70f, 48f);
            artRect.offsetMax = new Vector2(-70f, -96f);
            lineArt = art.GetComponent<Image>();
            lineArt.sprite = Resources.Load<Sprite>("Dialogue/Sleep");
            lineArt.preserveAspect = true;
            lineArt.raycastTarget = false;
            lineArt.enabled = false;
            lineText.alignment = TextAnchor.MiddleLeft;
            lineText.horizontalOverflow = HorizontalWrapMode.Wrap;
            lineText.verticalOverflow = VerticalWrapMode.Truncate;
        }
    }
}
