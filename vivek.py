class Person():
    def __init__(self,name,age,color):
        self.name=name
        self.age=age
        self.color = color

    
    def updateAge(self, newAge) -> any:
        self.age = newAge

        return "successfully updated the age"


    # defines what Vivek does when going to Gym
    def postToInstagram(self) :
        print("going to gym")

        #API to incvoke Instagram APIS
        #requests.payload("DP.jpeg") # present on laptop
        # requests.post("https://instagram.api.com/profile/viveksp/photo") #upload

        print("successfully posted")
        return

  


vivek = Person("vivek", 25, "brown")
vivek.postToInstagram()
print(vivek.age)

result = vivek.updateAge(27)
print(result)

print(vivek.age)

print(vivek)

