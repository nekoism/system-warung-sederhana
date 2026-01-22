import mysql.connector


db = mysql.connector.connect(
    host ='localhost',
    user ='root',
    password = '',
    database ='warung_mini'
)

def insert_item (code_barang, nama_barang, stock_barang, harga_barang) :
    cursor = db.cursor ()
    cursor.execute('INSERT INTO inventory1 (code_barang, nama_barang, stock_barang, harga_barang) Values (%s, %s, %s, %s)', (code_barang, nama_barang, stock_barang, harga_barang))
    db.commit()
    
    if cursor.rowcount > 0 : 
        print ('Data BERHASIL dimasukkan')
    else : 
        print ('Data GAGAL dimasukkan!')
    
def fetch_item():
    cursor = db.cursor ()
    cursor.execute('SELECT  * FROM inventory1')
    return cursor.fetchall()

