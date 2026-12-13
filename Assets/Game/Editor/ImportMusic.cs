using UnityEditor;

namespace Platformer.EditorTools
{
    /// <summary>把已经放进 Resources/Music 的两条配乐导入成 AudioClip。</summary>
    [InitializeOnLoad]
    static class ImportMusic
    {
        static ImportMusic()
        {
            AssetDatabase.ImportAsset("Assets/Game/Resources/Music/Surface.wav", ImportAssetOptions.ForceUpdate);
            AssetDatabase.ImportAsset("Assets/Game/Resources/Music/Inner.wav", ImportAssetOptions.ForceUpdate);
        }
    }
}
