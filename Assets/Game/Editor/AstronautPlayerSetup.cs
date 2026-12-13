using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Reflection;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

public static class AstronautPlayerSetup
{
    const string ModelPath = "Assets/Game/Models/Player/FishbowlAstronaut.fbx";

    static readonly string[] Scenes =
    {
        "Assets/Game/Scenes/Level0.unity",
        "Assets/Game/Scenes/Level1.unity",
        "Assets/Game/Scenes/Level2.unity",
        "Assets/Game/Scenes/Level3.unity",
        "Assets/Game/Scenes/Level4.unity",
    };

    public static void Diagnose()
    {
        foreach (UnityEngine.Object asset in AssetDatabase.LoadAllAssetsAtPath(ModelPath))
        {
            Debug.Log("ASSET " + asset.GetType().Name + " " + asset.name);
            if (asset is Material material)
            {
                Debug.Log("MAT " + material.name + " shader=" + (material.shader != null ? material.shader.name : "null")
                    + " color=" + material.color
                    + " main=" + (material.mainTexture != null ? material.mainTexture.name : "none"));
            }
            if (asset is Mesh mesh)
                Debug.Log("MESH " + mesh.name + " sub=" + mesh.subMeshCount + " verts=" + mesh.vertexCount);
            if (asset is GameObject go)
            {
                foreach (Renderer renderer in go.GetComponentsInChildren<Renderer>(true))
                {
                    Bounds bounds = renderer.bounds;
                    Debug.Log("RENDER " + renderer.name + " enabled=" + renderer.enabled
                        + " size=" + bounds.size + " mats=" + renderer.sharedMaterials.Length);
                }
                foreach (Transform t in go.GetComponentsInChildren<Transform>(true))
                    Debug.Log("XFORM " + t.name + " scale=" + t.localScale + " pos=" + t.localPosition);
            }
        }
    }

    public static void Reimport()
    {
        var importer = (ModelImporter)AssetImporter.GetAtPath(ModelPath);
        HumanDescription description = importer.humanDescription;
        description.upperLegTwist = 0f;
        description.lowerLegTwist = 0f;
        description.feetSpacing = 0f;
        importer.humanDescription = description;
        importer.SaveAndReimport();
        Avatar avatar = AssetDatabase.LoadAllAssetsAtPath(ModelPath).OfType<Avatar>().FirstOrDefault();
        Debug.Log("Reimported human=" + (avatar != null && avatar.isHuman) + " valid=" + (avatar != null && avatar.isValid));
    }

    public static void Install()
    {
        FixMaterials();
        Replace();
    }

    public static void Replace()
    {
        var importer = (ModelImporter)AssetImporter.GetAtPath(ModelPath);
        Avatar avatar = RebuildAvatar(importer);
        Debug.Log("Astronaut avatar human=" + (avatar != null && avatar.isHuman) + " valid=" + (avatar != null && avatar.isValid));
        GameObject model = AssetDatabase.LoadAssetAtPath<GameObject>(ModelPath);
        Shader urp = Shader.Find("Universal Render Pipeline/Lit");
        foreach (Material material in AssetDatabase.LoadAllAssetsAtPath(ModelPath).OfType<Material>())
        {
            if (urp != null && material.shader != null && !material.shader.name.Contains("Universal"))
                material.shader = urp;
        }

        foreach (string scenePath in Scenes)
        {
            var scene = EditorSceneManager.OpenScene(scenePath);
            GameObject player = GameObject.FindGameObjectWithTag("Player");
            var remove = new List<GameObject>();
            foreach (Transform child in player.transform)
            {
                if (child.name == "Geometry" || child.name == "Skeleton" || child.name == "FishbowlAstronaut")
                    remove.Add(child.gameObject);
            }
            foreach (GameObject child in remove)
                Object.DestroyImmediate(child);

            GameObject body = (GameObject)PrefabUtility.InstantiatePrefab(model);
            body.name = "FishbowlAstronaut";
            body.transform.SetParent(player.transform, false);
            body.transform.localPosition = Vector3.zero;
            body.transform.localRotation = Quaternion.identity;
            body.transform.localScale = Vector3.one;

            Animator animator = player.GetComponent<Animator>();
            animator.avatar = avatar;
            animator.applyRootMotion = false;

            CharacterController capsule = player.GetComponent<CharacterController>();
            capsule.height = 3f;
            capsule.radius = 0.36f;
            capsule.center = new Vector3(0f, 1.5f, 0f);

            Transform cameraRoot = player.transform.Find("PlayerCameraRoot");
            if (cameraRoot != null)
                cameraRoot.localPosition = new Vector3(0f, 1.9f, 0f);

            foreach (var camera in Object.FindObjectsOfType<Platformer.Player.ThirdPersonCamera>(true))
            {
                var so = new SerializedObject(camera);
                so.FindProperty("height").floatValue = 1.9f;
                so.FindProperty("distance").floatValue = 4.6f;
                so.ApplyModifiedPropertiesWithoutUndo();
            }

            EditorSceneManager.MarkSceneDirty(scene);
            EditorSceneManager.SaveScene(scene);
            Debug.Log("Replaced player in " + scenePath);
        }
    }

    static Avatar RebuildAvatar(ModelImporter importer)
    {
        importer.importAnimation = false;
        importer.materialImportMode = ModelImporterMaterialImportMode.ImportViaMaterialDescription;
        importer.animationType = ModelImporterAnimationType.Human;
        importer.avatarSetup = ModelImporterAvatarSetup.CreateFromThisModel;
        HumanDescription cleared = new HumanDescription();
        cleared.human = new HumanBone[0];
        cleared.skeleton = new SkeletonBone[0];
        cleared.upperLegTwist = 0f;
        cleared.lowerLegTwist = 0f;
        cleared.feetSpacing = 0f;
        cleared.armStretch = 0.05f;
        cleared.legStretch = 0.05f;
        importer.humanDescription = cleared;
        importer.SaveAndReimport();

        Avatar avatar = AssetDatabase.LoadAllAssetsAtPath(ModelPath).OfType<Avatar>().FirstOrDefault();
        Debug.Log("auto human=" + (avatar != null && avatar.isHuman) + " valid=" + (avatar != null && avatar.isValid));
        if (avatar != null && avatar.isHuman)
            return avatar;

        GameObject model = AssetDatabase.LoadAssetAtPath<GameObject>(ModelPath);
        Transform[] transforms = model.GetComponentsInChildren<Transform>(true);
        var skeleton = new List<SkeletonBone>();
        foreach (Transform bone in transforms)
        {
            var entry = new SkeletonBone
            {
                name = bone.name,
                position = bone.localPosition,
                rotation = bone.localRotation,
                scale = bone.localScale,
            };
            SetParent(ref entry, bone.parent == null ? "" : bone.parent.name);
            skeleton.Add(entry);
            Debug.Log("SKEL " + bone.name + " parent=" + (bone.parent == null ? "" : bone.parent.name));
        }

        string[][] pairs =
        {
            new[] { "Hips", "Hips" },
            new[] { "Spine", "Spine" },
            new[] { "Chest", "Spine1" },
            new[] { "UpperChest", "Spine2" },
            new[] { "Neck", "Neck" },
            new[] { "Head", "Head" },
            new[] { "LeftShoulder", "LeftShoulder" },
            new[] { "LeftUpperArm", "LeftArm" },
            new[] { "LeftLowerArm", "LeftForeArm" },
            new[] { "LeftHand", "LeftHand" },
            new[] { "RightShoulder", "RightShoulder" },
            new[] { "RightUpperArm", "RightArm" },
            new[] { "RightLowerArm", "RightForeArm" },
            new[] { "RightHand", "RightHand" },
            new[] { "LeftUpperLeg", "LeftUpLeg" },
            new[] { "LeftLowerLeg", "LeftLeg" },
            new[] { "LeftFoot", "LeftFoot" },
            new[] { "LeftToes", "LeftToeBase" },
            new[] { "RightUpperLeg", "RightUpLeg" },
            new[] { "RightLowerLeg", "RightLeg" },
            new[] { "RightFoot", "RightFoot" },
            new[] { "RightToes", "RightToeBase" },
        };
        var human = new HumanBone[pairs.Length];
        for (int i = 0; i < pairs.Length; i++)
        {
            human[i] = new HumanBone
            {
                boneName = pairs[i][1],
                humanName = pairs[i][0],
                limit = new HumanLimit { useDefaultValues = true },
            };
        }

        HumanDescription description = new HumanDescription();
        description.human = human;
        description.skeleton = skeleton.ToArray();
        description.upperLegTwist = 0f;
        description.lowerLegTwist = 0f;
        description.feetSpacing = 0f;
        description.armStretch = 0.05f;
        description.legStretch = 0.05f;
        importer.humanDescription = description;
        importer.animationType = ModelImporterAnimationType.Human;
        importer.avatarSetup = ModelImporterAvatarSetup.CreateFromThisModel;
        importer.SaveAndReimport();
        return AssetDatabase.LoadAllAssetsAtPath(ModelPath).OfType<Avatar>().FirstOrDefault();
    }

    static void SetParent(ref SkeletonBone bone, string parent)
    {
        object boxed = bone;
        FieldInfo field = typeof(SkeletonBone).GetField("parentName", BindingFlags.Instance | BindingFlags.Public | BindingFlags.NonPublic);
        if (field != null)
            field.SetValue(boxed, parent);
        else
            typeof(SkeletonBone).GetProperty("parentName", BindingFlags.Instance | BindingFlags.Public | BindingFlags.NonPublic).SetValue(boxed, parent);
        bone = (SkeletonBone)boxed;
    }

    public static void FixMaterials()
    {
        const string texturePath = "Assets/Game/Models/Player/FishbowlAstronaut_BaseColor.png";
        const string folder = "Assets/Game/Materials/Player";
        if (!AssetDatabase.IsValidFolder(folder))
            AssetDatabase.CreateFolder("Assets/Game/Materials", "Player");

        Texture2D color = AssetDatabase.LoadAssetAtPath<Texture2D>(texturePath);
        Shader shader = Shader.Find("Universal Render Pipeline/Lit");
        Material suit = MakeLit(folder + "/FishbowlSuit.mat", shader);
        suit.SetTexture("_BaseMap", color);
        suit.SetColor("_BaseColor", Color.white);
        suit.SetFloat("_Metallic", 0.85f);
        suit.SetFloat("_Smoothness", 0.62f);
        suit.SetFloat("_Surface", 0f);
        suit.SetOverrideTag("RenderType", "Opaque");
        suit.renderQueue = -1;

        Material formalin = MakeLit(folder + "/FishbowlFormalin.mat", shader);
        formalin.SetTexture("_BaseMap", null);
        formalin.SetColor("_BaseColor", new Color(0.93f, 0.55f, 0.06f, 1f));
        formalin.SetFloat("_Metallic", 0f);
        formalin.SetFloat("_Smoothness", 0.4f);
        formalin.SetFloat("_Surface", 0f);
        formalin.SetOverrideTag("RenderType", "Opaque");
        formalin.renderQueue = -1;

        Material glass = MakeLit(folder + "/FishbowlGlass.mat", shader);
        glass.SetTexture("_BaseMap", null);
        glass.SetColor("_BaseColor", new Color(0.95f, 0.97f, 0.98f, 0.15f));
        glass.SetFloat("_Metallic", 0f);
        glass.SetFloat("_Smoothness", 0.9f);
        glass.SetFloat("_Surface", 1f);
        glass.SetFloat("_Blend", 0f);
        glass.SetInt("_SrcBlend", (int)UnityEngine.Rendering.BlendMode.SrcAlpha);
        glass.SetInt("_DstBlend", (int)UnityEngine.Rendering.BlendMode.OneMinusSrcAlpha);
        glass.SetInt("_ZWrite", 0);
        glass.EnableKeyword("_SURFACE_TYPE_TRANSPARENT");
        glass.SetOverrideTag("RenderType", "Transparent");
        glass.renderQueue = 3000;
        EditorUtility.SetDirty(suit);
        EditorUtility.SetDirty(formalin);
        EditorUtility.SetDirty(glass);

        var importer = (ModelImporter)AssetImporter.GetAtPath(ModelPath);
        Remap(importer, "Material_0", suit);
        Remap(importer, "BakedMaterial", suit);
        Remap(importer, "Formalin", formalin);
        Remap(importer, "Glass", glass);
        Material back = MakeLit(folder + "/FishbowlBack.mat", shader);
        back.SetTexture("_BaseMap", null);
        back.SetColor("_BaseColor", new Color(0.82f, 0.84f, 0.86f, 1f));
        back.SetFloat("_Metallic", 0.9f);
        back.SetFloat("_Smoothness", 0.72f);
        back.SetFloat("_Surface", 0f);
        back.SetOverrideTag("RenderType", "Opaque");
        back.renderQueue = -1;
        EditorUtility.SetDirty(back);
        Remap(importer, "SuitBack", back);
        importer.SaveAndReimport();
        AssetDatabase.SaveAssets();
        Debug.Log("Astronaut materials remapped");
        RenderPreview();
    }

    static Material MakeLit(string path, Shader shader)
    {
        Material material = AssetDatabase.LoadAssetAtPath<Material>(path);
        if (material == null)
        {
            material = new Material(shader);
            AssetDatabase.CreateAsset(material, path);
        }
        else
        {
            material.shader = shader;
        }
        return material;
    }

    static void Remap(ModelImporter importer, string sourceName, Material material)
    {
        var id = new AssetImporter.SourceAssetIdentifier(typeof(Material), sourceName);
        importer.RemoveRemap(id);
        importer.AddRemap(id, material);
    }

    static void RenderPreview()
    {
        GameObject model = AssetDatabase.LoadAssetAtPath<GameObject>(ModelPath);
        GameObject body = (GameObject)PrefabUtility.InstantiatePrefab(model);
        body.transform.position = Vector3.zero;

        var lightGo = new GameObject("PreviewSun");
        Light light = lightGo.AddComponent<Light>();
        light.type = LightType.Directional;
        light.intensity = 1.3f;
        lightGo.transform.rotation = Quaternion.Euler(48f, -28f, 0f);

        var camGo = new GameObject("PreviewCamera");
        Camera cam = camGo.AddComponent<Camera>();
        cam.clearFlags = CameraClearFlags.SolidColor;
        cam.backgroundColor = new Color(0.07f, 0.07f, 0.08f);
        cam.fieldOfView = 32f;
        cam.nearClipPlane = 0.05f;
        cam.farClipPlane = 50f;

        string folder = @"E:\ZhangYunhao_Project04\_参考预览\模型\鱼缸宇航员黄液";
        Shoot(cam, body, folder + @"\游戏_正面.png", new Vector3(0f, 1.55f, 6.2f), new Vector3(0f, 1.45f, 0f));
        Shoot(cam, body, folder + @"\游戏_侧面.png", new Vector3(6.2f, 1.55f, 0f), new Vector3(0f, 1.45f, 0f));
        Object.DestroyImmediate(body);
        Object.DestroyImmediate(lightGo);
        Object.DestroyImmediate(camGo);
    }

    static void Shoot(Camera cam, GameObject body, string path, Vector3 from, Vector3 look)
    {
        cam.transform.position = from;
        cam.transform.LookAt(look);
        var rt = new RenderTexture(900, 1200, 24);
        cam.targetTexture = rt;
        cam.Render();
        RenderTexture.active = rt;
        var image = new Texture2D(900, 1200, TextureFormat.RGB24, false);
        image.ReadPixels(new Rect(0, 0, 900, 1200), 0, 0);
        image.Apply();
        File.WriteAllBytes(path, image.EncodeToPNG());
        cam.targetTexture = null;
        RenderTexture.active = null;
        Object.DestroyImmediate(rt);
        Object.DestroyImmediate(image);
        Debug.Log("Wrote " + path);
    }

    public static void Preview()
    {
        RenderPreview();
    }
}
