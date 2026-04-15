import logging

_logger = logging.getLogger(__name__)


def migrate(cr, version):
    """
    Script de pre-migración para Odoo 18.0.
    Este script se asegura de que el color configurado en Odoo 16 se traslade
    al campo nativo de Odoo 18 antes de limpiar el estado del módulo.
    """
    if not version:
        return

    _logger.info(
        "Iniciando migración de datos de Website Sale Tag Filter hacia Odoo 18.0..."
    )

    # Comprobar que ambas columnas existen en memoria
    cr.execute(
        """
        SELECT column_name
        FROM information_schema.columns
        WHERE table_name='product_tag' AND column_name='ecommerce_color';
    """
    )
    if cr.fetchone():
        _logger.info(
            "Columna 'ecommerce_color' detectada. Traspasando datos al campo nativo 'color'..."
        )

        # Volcar datos de 'ecommerce_color' a 'color' (Odoo 18 native)
        cr.execute(
            """
            UPDATE product_tag
            SET color = ecommerce_color
            WHERE ecommerce_color IS NOT NULL;
        """
        )

        _logger.info(
            "Datos de colores de la v16.0 migrados con éxito a la arquitectura v18.0."
        )
    else:
        _logger.info(
            "Columna 'ecommerce_color' no encontrada. Se omite el traspaso de información."
        )
