class Node:
    def __init__(self,key):
        self.left = None
        self.right= None
        self.val = key

def insertion(root,key):
    if root is None:
        return Node(key)
    else : 
        if root.val == key:
            return root
        elif root.val < key:
            root.right = insertion(root.right , key)
        else:
            root.left = insertion(root.left , key)

    return root
        
def inorder(root):
    if root:
        inorder(root.left)
        print(root.val , end=" ")
        inorder(root.right)

def search(root,key):
    if root is None or root.val == key:
        return root.val
    elif root.val < key:
        print("Searching upon the right side")
        return search(root.right,key)

    else:
        print("Searching upon the left side")
        return search(root.left  , key)
    
if __name__ == "__main__":
    r= Node(50)
    r=insertion(r,30)
    r=insertion(r,20)
    r=insertion(r,40)
    r=insertion(r,70)
    r=insertion(r,60)
    r=insertion(r,80)

    inorder(r)
    print(search(r, 70))