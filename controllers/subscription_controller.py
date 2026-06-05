# controllers/subscription_controller.py
from models.subscription import SubscriptionModel

class SubscriptionController:
    def __init__(self):
        self.model = SubscriptionModel()

    def add_new_subscription(self, form_data):
        provider = form_data.get("provider")
        price = form_data.get("price")
        
        # NFR Validation: Boş alan ve eksi fiyat kontrolü
        if not provider or not price:
            return {"status": "error", "message": "Provider Name and Price are mandatory fields!"}
        
        try:
            price_float = float(price)
            if price_float <= 0:
                return {"status": "error", "message": "Price must be a positive number!"}
        except ValueError:
            return {"status": "error", "message": "Invalid price format!"}

        # Veriyi kaydet (S01 Gereksinimi)
       # Önceden "Monthly" olarak elle yazdığımız yeri dinamik hale getirdik
        self.model.save_subscription(
            provider, 
            price_float, 
            form_data.get("currency"), 
            form_data.get("cycle"), # HTML'den gelen veri buraya eklendi
            form_data.get("category"), 
            form_data.get("date")
        )
        return {"status": "success", "message": f"{provider} subscription successfully added!"}

    # Modeldeki tüm verileri View'a (HTML'e) yollamak için fonksiyon
    def get_all_subscriptions(self):
        return self.model.database