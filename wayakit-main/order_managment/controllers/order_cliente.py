from odoo.http import Controller , route , request
import json

class ResPartner(Controller):
    @route("/new/cliente",type="http",auth="public",csrf=False,methods=['POST'])
    def new_cliente(self,**kwargs):
        name = kwargs.get("name")
        if not name:
            
            return request.make_response(
                json.dumps({"message": "Falta el nombre"})
            )
        
        
        
        new_cliente = request.env["res.partner"].sudo().create({
            "name": name
        })
        
        if new_cliente:
            return request.make_response(
                json.dumps(
                    {
                        "message": "Creado con exito",
                        "id": new_cliente.id
                    }
                )
            )

        return request.make_response(
                json.dumps(
                    {
                        "message": "Error al crear cliente",
                    },
                )
            )
    
    
    
    @route("/new/sale_order", type="http", auth="public", csrf=False, methods=["POST"])
    def new_sale_order(self, **kwargs):
        partner_id = kwargs.get("partner_id")
        order_lines_raw = kwargs.get("order_lines")

        if not partner_id:
            return request.make_response(
                json.dumps({"message": "Falta el partner_id"}),
                headers={'Content-Type': 'application/json'}
            )

        if not order_lines_raw:
            return request.make_response(
                json.dumps({"message": "Faltan las líneas de pedido"}),
                headers={'Content-Type': 'application/json'}
            )

        try:
            order_lines = json.loads(order_lines_raw)
        except Exception:
            return request.make_response(
                json.dumps({"message": "Formato incorrecto en order_lines"}),
                headers={'Content-Type': 'application/json'}
            )

        sale_order = request.env["sale.order"].sudo().create({
            "partner_id": int(partner_id),
        })

        for line in order_lines:
            product_id = line.get("product_id")
            qty = line.get("quantity", 1)

            if not product_id:
                continue

            request.env["sale.order.line"].sudo().create({
                "order_id": sale_order.id,
                "product_id": int(product_id),
                "product_uom_qty": float(qty),
            })

        return request.make_response(
            json.dumps({
                "message": "Orden de venta creada con éxito",
                "order_id": sale_order.id
            }),
            headers={'Content-Type': 'application/json'}
        )
