class CacheElement:
    def __init__(self, key:int, value:int):
        self.key=key
        self.value=value
        self.prev=None
        self.following=None
    def remove(self):
        self.prev.following=self.following
        self.following.prev=self.prev
    
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity=capacity
        self.storage={}
        
        self.head=CacheElement(0,0)
        self.tail=CacheElement(0,0)

        self.head.following=self.tail
        self.tail.prev=self.head
        

    def get(self, key: int) -> int:
        if key in self.storage:
            element=self.storage[key]
            element.remove()
            self.insert(element)
            return element.value
        else:
            return -1
        
        

    def put(self, key: int, value: int) -> None:
        if key in self.storage:
            element=self.storage[key]
            element.value=value
            element.remove()
            self.insert(element)
            return 
        if len(self.storage)==self.capacity:
            lru=self.head.following
            lru.remove()
            del self.storage[lru.key]
        element=CacheElement(key,value)
        self.storage[key]=element
        self.insert(element)




    def insert(self, cacheElement:CacheElement):
        self.tail.prev.following=cacheElement #final element points to new element
        cacheElement.prev=self.tail.prev #new element's prev points to final element
        cacheElement.following=self.tail #new element points to tail
        self.tail.prev=cacheElement
    
       


    


            
        
