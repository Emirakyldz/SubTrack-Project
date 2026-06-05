# app.py
from flask import Flask, request, render_template_string, redirect, url_for, flash
from controllers.subscription_controller import SubscriptionController
import os

app = Flask(__name__)
# Session (Oturum) güvenliği ve Flash mesajlar için zorunlu bir gizli anahtar (NFR: Security)
app.secret_key = "subtrack_super_secret_key_2026" 

controller = SubscriptionController()

@app.route('/', methods=['GET', 'POST'])
def index():
    # 1. Eğer formdan veri geldiyse (POST)
    if request.method == 'POST':
        result = controller.add_new_subscription(request.form)
        
        # Sonucu 'flash' mesajı olarak belleğe kaydet (Kategori: success veya error)
        flash(result['message'], result['status'])
        
        # İşlem bitince anasayfaya yönlendir (Redirect). Böylece F5 yapınca form tekrar gönderilmez!
        return redirect(url_for('index'))
    
    # 2. Eğer sayfaya normal girildiyse (GET) veya yönlendirmeden gelindiyse
    subscriptions = controller.get_all_subscriptions()
    
    view_path = os.path.join(os.path.dirname(__file__), 'views', 'add_subscription.html')
    with open(view_path, 'r', encoding='utf-8') as f:
        html_content = f.read()
        
    return render_template_string(html_content, subscriptions=subscriptions)

if __name__ == '__main__':
    app.run(debug=True)