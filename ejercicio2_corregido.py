# ejercicio2_gestor_documentos.py
from datetime import datetime
import json

"""
Aplica el principio SOLID Open/Closed Principle, antes con los if y elif estaba más harcodeadas las opciones, 
si quierías agregar más tenías que modificar el código original, ahora se implementaron clases para cada opcion,
y si se quieren añadir funcionalidades se crean más clases.

Aplica el principio SOLID de Single Responsibility Principle, antes la clase ReportSystem tenía muchas responsabilidades,
ahora esas responsabilidades se dividieron en clases y cada una tiene su objetivo específico

De patrón de diseño se implementó el Strategy, ya que se crean diferentes estrategias para generar reportes, formatos y métodos de entrega. 
Antes todo eso se manejaba con if else.

"""

# se cambiaron las opciones if else de la clase ReportSystem por clases especificas
class ReportStrategy:
    def generate_content(self, data, timestamp):
        pass


class SalesReport(ReportStrategy):
    def generate_content(self, data, timestamp):
        report_content = ""

        report_content += "="*60 + "\n"
        report_content += "           REPORTE DE VENTAS\n"
        report_content += "="*60 + "\n"
        report_content += f"Fecha de generación: {timestamp}\n\n"
            
        total_sales = sum(item['amount'] for item in data['sales'])
        report_content += f"Total de ventas: ${total_sales:.2f}\n"
        report_content += f"Número de transacciones: {len(data['sales'])}\n"
        report_content += f"Periodo: {data['period']}\n\n"
            
        report_content += "Detalle de ventas:\n"
        report_content += "-" * 60 + "\n"
        for sale in data['sales']:
            report_content += f"  • Producto: {sale['product']} - ${sale['amount']:.2f}\n"
            
        return report_content


class InventoryReport(ReportStrategy):
    def generate_content(self, data, timestamp):
        report_content = ""

        report_content += "="*60 + "\n"
        report_content += "           REPORTE DE INVENTARIO\n"
        report_content += "="*60 + "\n"
        report_content += f"Fecha de generación: {timestamp}\n\n"
            
        total_items = sum(item['quantity'] for item in data['items'])
        report_content += f"Total de productos: {total_items}\n"
        report_content += f"Categorías: {len(set(item['category'] for item in data['items']))}\n\n"
            
        report_content += "Inventario actual:\n"
        report_content += "-" * 60 + "\n"
        for item in data['items']:
            report_content += f"  • {item['name']} ({item['category']}): {item['quantity']} unidades\n"
        
        return report_content


class FinancialReport(ReportStrategy):
    def generate_content(self, data, timestamp):
        report_content = ""

        report_content += "="*60 + "\n"
        report_content += "           REPORTE FINANCIERO\n"
        report_content += "="*60 + "\n"
        report_content += f"Fecha de generación: {timestamp}\n\n"
            
        report_content += f"Ingresos: ${data['income']:.2f}\n"
        report_content += f"Gastos: ${data['expenses']:.2f}\n"
        report_content += f"Balance: ${data['income'] - data['expenses']:.2f}\n"
        
        return report_content
    
# formas de formato

class FormatStrategy:
    def format(self, content):
        raise NotImplementedError

class PdfFormat(FormatStrategy):
    def format(self, content):
        print(" Generando reporte en formato PDF...")
        return f"[PDF FORMAT]\n{content}\n[END PDF]"

class ExcelFormat(FormatStrategy):
    def format(self, content):
        print(" Generando reporte en formato Excel...")
        return f"[EXCEL FORMAT]\n{content}\n[END EXCEL]"

class HtmlFormat(FormatStrategy):
    def format(self, content):
        print(" Generando reporte en formato HTML...")
        return f"<html><body><pre>{content}</pre></body></html>"
    
# formas de entregas

class DeliveryStrategy:
    def deliver(self, report_type):
        pass

class EmailDelivery(DeliveryStrategy):
    def deliver(self, report_type):
        print(" Enviando reporte por email...")
        print("   Destinatario: admin@company.com")

class DownloadDelivery(DeliveryStrategy):
    def deliver(self, report_type):
        print(" Reporte disponible para descarga")
        print(f"report_{report_type}_{datetime.now().strftime('%Y%m%d_%H%M%S')}")

class CloudDelivery(DeliveryStrategy):
    def deliver(self, report_type):
        print(" Subiendo reporte a la nube...")
        print(f"   URL: https://cloud.company.com/reports/{report_type}")



# por ende se cambio la clase ReportSystem para que use las clases de arriba
class ReportSystem:
    def __init__(self):
        self.reports_generated = []

        self.strategies = {
            'sales': SalesReport(),
            'inventory': InventoryReport(),
            'financial': FinancialReport()
        }

        self.format_strategies = {
            'pdf': PdfFormat(),
            'excel': ExcelFormat(),
            'html': HtmlFormat()
        }

        self.delivery_strategies = {
            'email': EmailDelivery(),
            'download': DownloadDelivery(),
            'cloud': CloudDelivery()
        }

    def generate_report(self, report_type, data, output_format, delivery_method):

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        strategy = self.strategies.get(report_type)
        report_content = strategy.generate_content(data, timestamp)

        # formato
        format_strategy = self.format_strategies.get(output_format)
        formatted_report = format_strategy.format(report_content)

        # entrega
        delivery_strategy = self.delivery_strategies.get(delivery_method)
        delivery_strategy.deliver(report_type)


        print("\n Reporte generado exitosamente\n")
        print(formatted_report)
        print("\n" + "="*60 + "\n")

        return formatted_report


# Código de prueba
if __name__ == "__main__":
    system = ReportSystem()
    
    # Reporte de ventas
    sales_data = {
        'period': 'Enero 2024',
        'sales': [
            {'product': 'Laptop HP', 'amount': 899.99},
            {'product': 'Mouse Logitech', 'amount': 25.50},
            {'product': 'Teclado Mecánico', 'amount': 120.00},
            {'product': 'Monitor LG 24"', 'amount': 199.99}
        ]
    }
    
    system.generate_report('sales', sales_data, 'pdf', 'email')
    
    # Reporte de inventario
    inventory_data = {
        'items': [
            {'name': 'Laptop HP', 'category': 'Computadoras', 'quantity': 15},
            {'name': 'Mouse Logitech', 'category': 'Accesorios', 'quantity': 50},
            {'name': 'Teclado Mecánico', 'category': 'Accesorios', 'quantity': 30},
            {'name': 'Monitor LG', 'category': 'Pantallas', 'quantity': 20}
        ]
    }
    
    system.generate_report('inventory', inventory_data, 'excel', 'download')
    
    # Reporte financiero
    financial_data = {
        'income': 50000.00,
        'expenses': 32000.00
    }
    
    system.generate_report('financial', financial_data, 'html', 'cloud')
    
    # Mostrar historial
    print("\nHISTORIAL DE REPORTES GENERADOS:")
    print(json.dumps(system.get_report_history(), indent=2))
