# ejercicio1_tienda_online.py
import json
from datetime import datetime

"""
Aplica el principio SOLID Open/Closed Principle, antes con los if y elif estaba más harcodeadas las opciones
que se tenían de notificaciones, si quierías agregar más tenías que modificar el código original, ahora se implementaron 
clases para cada tipo de notificacion,y si se quieren añadir nuevas se crean más clases.

Un patrón implementado es el de Factory Method, ya que se crean diferentes tipos de notificaciones (Email, SMS, Push), 
y estas notificaciones son creadas a través de una interfaz común (NotificationStrategy). En OrderNotificationSystem,
se decide segun las opciones disponibles, que tipo de notificación crear y enviar.
"""
# Se cambiaron los if else de class OrderNotificationSystem por clases diferentes, que tuveiran su propia funcionalidad

class NotificationStrategy:
    def send(self, order_data):
        pass


class EmailNotification(NotificationStrategy):
    def send(self, order_data):
        customer = order_data['customer']
        order_id = order_data['order_id']
        total = order_data['total']
        
        # Lógica de email
        message = f"Estimado {customer['name']}, su pedido #{order_id} por ${total} ha sido confirmado."
        print(f" EMAIL enviado a {customer['email']}")
        print(f"   Asunto: Confirmación de Pedido #{order_id}")
        print(f"   Mensaje: {message}\n")

        return {
            'type': 'email',
            'to': customer['email'],
            'message': message,
            'timestamp': datetime.now().isoformat()
        }


class SmsNotification(NotificationStrategy):
    def send(self, order_data):
        customer = order_data['customer']
        order_id = order_data['order_id']
        total = order_data['total']

        # Lógica de SMS
        message = f"Pedido #{order_id} confirmado. Total: ${total}. Gracias por su compra!"
        print(f" SMS enviado a {customer['phone']}")
        print(f"   Mensaje: {message}\n")

        return {
            'type': 'sms',
            'to': customer['phone'],
            'message': message,
            'timestamp': datetime.now().isoformat()
        }


class PushNotification(NotificationStrategy):
    def send(self, order_data):
        customer = order_data['customer']
        order_id = order_data['order_id']
        total = order_data['total']

        # Lógica de notificación push
        message = f"¡Pedido confirmado! #{order_id} - ${total}"
        print(f" PUSH enviada al dispositivo {customer['device_id']}")
        print(f"   Mensaje: {message}\n")

        return {
            'type': 'push',
            'to': customer['device_id'],
            'message': message,
            'timestamp': datetime.now().isoformat()
        }


# Por ende cambio la implementación de OrderNotificationSystem, ahora usa las clases de arriba

class OrderNotificationSystem:
    def __init__(self):
        self.notifications_sent = []

        self.strategies = {
            'email': EmailNotification(),
            'sms': SmsNotification(),
            'push': PushNotification()
        }

    def process_order(self, order_data, notification_types):
        """
        Procesa un pedido y envía notificaciones según los tipos especificados.
        notification_types puede incluir: 'email', 'sms', 'push'
        """
                
        print(f"\n{'='*50}")
        print(f"Procesando pedido #{order_data['order_id']}")
        print(f"Cliente: {order_data['customer']['name']}")
        print(f"Total: ${order_data['total']}")
        print(f"{'='*50}\n")

        # llama a la estrategia de notificacion correspondiente
        for notif_type in notification_types:
            strategy = self.strategies.get(notif_type)
            if strategy:
                record = strategy.send(order_data)
                self.notifications_sent.append(record)

    def get_notification_history(self):
        """Devuelve el historial de notificaciones"""
        return self.notifications_sent


# Código de prueba
if __name__ == "__main__":
    system = OrderNotificationSystem()
    
    # Pedido 1: Cliente premium (todos los canales)
    order1 = {
        'order_id': 'ORD-001',
        'customer': {
            'name': 'Ana García',
            'email': 'ana.garcia@email.com',
            'phone': '+34-600-123-456',
            'device_id': 'DEVICE-ABC-123'
        },
        'total': 150.50
    }
    
    system.process_order(order1, ['email', 'sms', 'push'])
    
    # Pedido 2: Cliente estándar (solo email)
    order2 = {
        'order_id': 'ORD-002',
        'customer': {
            'name': 'Carlos Ruiz',
            'email': 'carlos.ruiz@email.com',
            'phone': '+34-600-789-012',
            'device_id': 'DEVICE-XYZ-789'
        },
        'total': 75.00
    }
    
    system.process_order(order2, ['email'])
    
    # Mostrar historial
    print("\n" + "="*50)
    print("HISTORIAL DE NOTIFICACIONES")
    print("="*50)
    history = system.get_notification_history()
    print(json.dumps(history, indent=2, ensure_ascii=False))

