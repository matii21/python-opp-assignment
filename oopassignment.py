# Activity 1: Smartphone Class with Inheritance and Encapsulation
class Smartphone:
    def __init__(self, brand, model, storage, battery_level=100):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery_level = battery_level
        self.is_on = False
        self.apps = []
    
    def power_on(self):
        if self.battery_level > 5:
            self.is_on = True
            print(f"{self.brand} {self.model} is now powered on! 📱")
        else:
            print("Battery too low to power on. Please charge first. ⚡")
    
    def power_off(self):
        self.is_on = False
        print(f"{self.brand} {self.model} is now powered off. 🔌")
    
    def install_app(self, app_name):
        if self.is_on:
            self.apps.append(app_name)
            print(f"App '{app_name}' installed successfully! 📲")
        else:
            print("Cannot install app. Phone is powered off. ❌")
    
    def use_phone(self, minutes):
        if self.is_on and self.battery_level > 0:
            battery_drain = minutes * 0.5
            self.battery_level = max(0, self.battery_level - battery_drain)
            print(f"Used phone for {minutes} minutes. Battery now at {self.battery_level:.1f}% 🔋")
    
    def charge(self, minutes):
        charge_amount = minutes * 1
        self.battery_level = min(100, self.battery_level + charge_amount)
        print(f"Charged for {minutes} minutes. Battery now at {self.battery_level:.1f}% ⚡")
    
    def display_info(self):
        print(f"\n{self.brand} {self.model}")
        print(f"Storage: {self.storage}GB")
        print(f"Battery: {self.battery_level:.1f}%")
        print(f"Power Status: {'On' if self.is_on else 'Off'}")
        print(f"Installed Apps: {', '.join(self.apps) if self.apps else 'None'}")

class SecureSmartphone(Smartphone):
    def __init__(self, brand, model, storage, password):
        super().__init__(brand, model, storage)
        self.__password = password
        self.__is_locked = True
    
    def unlock(self, password):
        if password == self.__password:
            self.__is_locked = False
            print("Phone unlocked successfully! 🔓")
            return True
        else:
            print("Incorrect password! ❌")
            return False
    
    def lock(self):
        self.__is_locked = True
        print("Phone locked! 🔒")
    
    def install_app(self, app_name, password):
        if not self.__is_locked and self.unlock(password):
            super().install_app(app_name)
# Activity 2: Polymorphism with Animal Classes
class Animal:
    def __init__(self, name):
        self.name = name
    
    def move(self):
        pass

class Bird(Animal):
    def move(self):
        return f"{self.name} is flying! 🕊️"

class Fish(Animal):
    def move(self):
        return f"{self.name} is swimming! 🐠"

class Dog(Animal):
    def move(self):
        return f"{self.name} is running! 🐕"

class Snake(Animal):
    def move(self):
        return f"{self.name} is slithering! 🐍"

class Car:
    def __init__(self, model):
        self.model = model
    
    def move(self):
        return f"{self.model} is driving! 🚗"

class Plane:
    def __init__(self, model):
        self.model = model
    
    def move(self):
        return f"{self.model} is flying! ✈️"

class Boat:
    def __init__(self, model):
        self.model = model
    
    def move(self):
        return f"{self.model} is sailing! ⛵"

def demonstrate_movement(entities):
    for entity in entities:
        print(entity.move())