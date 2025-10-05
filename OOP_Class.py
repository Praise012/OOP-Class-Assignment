# Base class: Smartphone
class Smartphone:
    def __init__(self, brand, model, storage, battery_life):
        self.brand = brand
        self.model = model
        self._storage = storage  # Encapsulated attribute
        self.battery_life = battery_life
        self.is_on = False

    def power_on(self):
        self.is_on = True
        print(f"{self.brand} {self.model} is now ON.")

    def power_off(self):
        self.is_on = False
        print(f"{self.brand} {self.model} is now OFF.")

    def get_storage(self):
        return f"{self._storage}GB"

    def set_storage(self, new_storage):
        if new_storage >= self._storage:
            self._storage = new_storage
            print(f"Storage upgraded to {self._storage}GB.")
        else:
            print("Cannot downgrade storage.")

    def __str__(self):
        return f"{self.brand} {self.model} | Storage: {self._storage}GB | Battery: {self.battery_life}h"


# Subclass: CameraPhone (inherits from Smartphone)
class CameraPhone(Smartphone):
    def __init__(self, brand, model, storage, battery_life, camera_megapixels):
        super().__init__(brand, model, storage, battery_life)
        self.camera_megapixels = camera_megapixels

    def take_photo(self):
        if self.is_on:
            print(f"📸 Photo taken with {self.camera_megapixels}MP camera.")
        else:
            print("Cannot take photo. Phone is OFF.")

    # Polymorphism: override __str__ method
    def __str__(self):
        base_info = super().__str__()
        return f"{base_info} | Camera: {self.camera_megapixels}MP"


# Subclass: GamingPhone (inherits from Smartphone)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery_life, gpu_model):
        super().__init__(brand, model, storage, battery_life)
        self.gpu_model = gpu_model

    def launch_game(self, game_name):
        if self.is_on:
            print(f"🎮 Launching '{game_name}' on {self.gpu_model} GPU...")
        else:
            print("Cannot launch game. Phone is OFF.")

    def __str__(self):
        base_info = super().__str__()
        return f"{base_info} | GPU: {self.gpu_model}"


# Example usage
def main():
    # Create a basic smartphone
    phone1 = Smartphone("Nokia", "3310", 16, 24)
    print(phone1)
    phone1.power_on()
    phone1.set_storage(32)
    print("Updated storage:", phone1.get_storage())
    phone1.power_off()
    print()

    # Create a camera phone
    phone2 = CameraPhone("Samsung", "Galaxy S25", 128, 20, 108)
    print(phone2)
    phone2.power_on()
    phone2.take_photo()
    phone2.power_off()
    print()

    # Create a gaming phone
    phone3 = GamingPhone("Asus", "ROG Phone 7", 256, 18, "Adreno 740")
    print(phone3)
    phone3.power_on()
    phone3.launch_game("Call of Duty Mobile")
    phone3.power_off()


if __name__ == "__main__":
    main()