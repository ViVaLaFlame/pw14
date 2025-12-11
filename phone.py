class Phone:
  def __init__(
      self,
      brand: str,
      model: str,
      price: float,
      color: str,
      storage: int,
      is_in_stock: bool,

  ) -> None:
    self.brand = brand
    self.model = model
    self.price = price
    self.color = color
    self.storage = storage
    self.is_in_stock = is_in_stock

  def get_full_name(self):
    return f"{self.brand} {self.model}"
  
  def apply_discount(self, discount_percent: float):
    if discount_percent < 0 or discount_percent > 100:
      raise ValueError("Процент скидки должен быть в диапазоне от 0 до 100")
    
    discount_amount = self.price * discount_percent / 100
    self.price -= discount_amount

  def check_availability(self):
    return "В наличии" if self.is_in_stock else "Нет в наличии"
  
  def __str__(self):
    availability = "✓ В наличии" if self.is_in_stock else "✗ Нет в наличии"
    return (f"Телефон: {self.get_full_name()}\n"
            f"Цвет: {self.color}\n"
            f"Память: {self.storage} ГБ\n"
            f"Цена: ${self.price:.2f}\n"
            f"Статус: {availability}")
  

iphone = Phone(
  brand="Apple",
  model="iPhone 17",
  price=699.99,
  color="Белый",
  storage=256,
  is_in_stock=True
)

samsung = Phone(
  brand="Samsung",
  model="Galaxy S25 Ultra",
  price=1299.99,
  color="Черный оникс",
  storage=256,
  is_in_stock=True
)

pixel = Phone(
  brand="Google",
  model="Pixel 9 Pro",
  price=999.99,
  color="Бирюзовый",
  storage=128,
  is_in_stock=False
)

xiaomi = Phone(
  brand="Xiaomi",
  model="17 Pro",
  price=1099.99,
  color="Белый",
  storage=512,
  is_in_stock=True
)

print(f"iPhone: {iphone.get_full_name()}")
print(f"Samsung: {samsung.get_full_name()}")
print(f"Pixel: {pixel.get_full_name()}")
print(f"Xiaomi: {xiaomi.get_full_name()}")


print(f"\nЦена iPhone до скидки: ${iphone.price:.2f}")
iphone.apply_discount(15)
print(f"Цена iPhone после 15% скидки: ${iphone.price:.2f}")

print(f"\nЦена Samsung до скидки: ${samsung.price:.2f}")
samsung.apply_discount(10)
print(f"Цена Samsung после 10% скидки: ${samsung.price:.2f}")

print(f"\nЦена Xiaomi до скидки: ${xiaomi.price:.2f}")
xiaomi.apply_discount(5)
print(f"Цена Xiaomi после 5% скидки: ${xiaomi.price:.2f}")

print(f"\nПопытка применить скидку 120% на Pixel...")
try:
    pixel.apply_discount(120)
except ValueError as e:
    print(f"Ошибка: {e}")


print(f"\niPhone: {iphone.check_availability()}")
print(f"Samsung: {samsung.check_availability()}")
print(f"Pixel: {pixel.check_availability()}")
print(f"Xiaomi: {xiaomi.check_availability()}")

print("\niPhone:")
print(iphone)

print("\nSamsung:")
print(samsung)

print("\nPixel:")
print(pixel)

print("\nXiaomi:")
print(xiaomi)

print(f"\nТекущее наличие Pixel: {pixel.check_availability()}")
pixel.is_in_stock = True
print(f"Новое наличие Pixel: {pixel.check_availability()}")

print(f"\nЦена iPhone перед второй скидкой: ${iphone.price:.2f}")
iphone.apply_discount(5)
print(f"Цена iPhone после еще 5% скидки: ${iphone.price:.2f}")

phones = [iphone, samsung, pixel, xiaomi]
for i, phone in enumerate(phones, 1):
    print(f"\n{i}. {phone.get_full_name()}:")
    print(f"   Цвет: {phone.color}")
    print(f"   Память: {phone.storage} ГБ")
    print(f"   Цена: ${phone.price:.2f}")
    print(f"   Наличие: {phone.check_availability()}")
    print()