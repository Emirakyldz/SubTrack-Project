class SubscriptionModel:
    def __init__(self):

        self.database = []

    def save_subscription(self, provider_name, price, currency, cycle, category, date):
        new_record = {
            "id": len(self.database) + 1,
            "provider": provider_name,
            "price": price,
            "currency": currency,
            "cycle": cycle,
            "category": category,
            "date": date
        }
        self.database.append(new_record)
        return True