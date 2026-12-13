using UnityEngine;
using Platformer.Dialogue;

namespace Platformer.Interaction
{
    /// <summary>
    /// 放在告示牌或 NPC 上。玩家走过来按交互键时，用 GameplayDialogue 打开对话。
    /// 翻页和关闭不在这里处理。
    /// </summary>
    public class DialogueTrigger : MonoBehaviour, IInteractable
    {
        [SerializeField] private DialogueData dialogue;

        public void Interact(GameObject interactor)
        {
            GameplayDialogue.Play(dialogue);
        }

        private void OnTriggerExit(Collider other)
        {
            if (other.CompareTag("Player"))
                DialogueUIController.Instance.CloseIfSource(dialogue);
        }
    }
}
