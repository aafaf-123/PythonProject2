from peewee import *
import os

# Создаем подключение прямо здесь
mysql_db = MySQLDatabase(
    'AbaE1234_apitest',
    user='AbaE1234_TEST',
    password='111111',
    host='10.11.13.118',
    port=3306
)


class Product(Model):
    id = PrimaryKeyField()
    name = CharField(max_length=255)
    sku = CharField(unique=True, max_length=100)
    currentStock = IntegerField(default=0)
    minStock = IntegerField(default=0)
    created_at = DateTimeField(constraints=[SQL('DEFAULT CURRENT_TIMESTAMP')])

    class Meta:
        database = mysql_db
        table_name = 'products'


if __name__ == "__main__":
    mysql_db.connect()
    mysql_db.create_tables([Product])
    print("Таблица products создана!")