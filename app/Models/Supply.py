from peewee import *

# Создаем подключение прямо здесь
mysql_db = MySQLDatabase(
    'AbaE1234_apitest',
    user='AbaE1234_TEST',
    password='111111',
    host='10.11.13.118',
    port=3306
)

class Supply(Model):
    '''
    Модель описывающая таблицу Поставок
    id - первичный ключ
    productId - ID товара
    supplierName - название поставщика
    quantity - количество
    supplyDate - дата поставки
    '''
    id = PrimaryKeyField()
    productId = IntegerField()
    supplierName = CharField(max_length=255)
    quantity = IntegerField()
    supplyDate = DateTimeField(constraints=[SQL('DEFAULT CURRENT_TIMESTAMP')])
    created_at = DateTimeField(constraints=[SQL('DEFAULT CURRENT_TIMESTAMP')])

    class Meta:
        database = mysql_db
        table_name = 'supplies'

if __name__ == "__main__":
    mysql_db.connect()
    mysql_db.create_tables([Supply])
    print("Таблица supplies создана!")