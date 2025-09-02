class Device:
    def __init__(self, brand, model):
        self.brand = brand        
        self.model = model        

    def device_info(self):
        return f"{self.brand} {self.model}"
    

class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)

        self.__storage = storage  
        self.__battery = battery  

    def get_storage(self):
        return f"{self.__storage} GB"

    def set_storage(self, storage):
        if storage > 0:
            self.__storage = storage
        else:
            print("Storage must be positive!")

    def device_info(self):
        return f"{self.brand} {self.model} | Storage: {self.__storage}GB | Battery: {self.__battery}mAh"


phone1 = Smartphone("Samsung", "Galaxy S21", 128, 4000)
phone2 = Smartphone("Apple", "iPhone 14", 256, 3500)

print(phone1.device_info())
print(phone2.device_info())

phone1.set_storage(256)
print(phone1.get_storage())   

phone2.set_storage(-64) 
