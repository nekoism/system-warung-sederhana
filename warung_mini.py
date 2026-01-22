from Service import db
from libs import welcome_message
from time import sleep

def add() :
    code_barang = input('CODE BARANG : ')
    nama_barang = input('NAMA BARANG : ')
    stock_barang =int(input('QTY BARANG  : '))
    harga_barang = int(input('HARGA BARANG : '))
    
    db.insert_item (code_barang, nama_barang, stock_barang, harga_barang)
    

def check () :
    items = db.fetch_item()
    for item in items :
        code_barang = item[1]
        nama_barang = item[2]
        stock_barang= item[3]
        harga_barang= item[4]
        print(f'''
    {code_barang}
    NAMA BARANG  = {nama_barang} | RP.{harga_barang}
    {stock_barang} QTY''')
        
    


def start () :    
    welcome_message ('Warung Mini')
    
    Menu = int(input('System Warung Mini :\n1.Data Barang\n2.Input data barang\n3.Keluar\n\nSilahkan Pilih Menu yang ingin di Akses : '))
    
    if Menu == 1 :
        check()
        while True :
            back = input('\nKetik "BACK" untuk kembali "EXIT" untuk keluar dari program : ')
            
            if back == 'BACK' :
                start()
                break
            elif back == 'EXIT' :
                Exit()
                break
            elif back == '' :
                continue
            else:
                continue
    elif Menu == 2 :
        add()
        while True :
            back = input('Pilih "Y" untuk add item dan "N" untuk kembali ke menu utama : ')
            if back == 'Y':
                add()
                
            elif back == 'N' : 
                start()
            else:
                back = input('Hanya Y/N saja : ')
                continue
            

    elif Menu == 3 :
        Exit()
    elif Menu == '':
        input('Masukkan data barang yang ingin di input: ')
    

def Exit() :
    print ('Program akan dihentikan...')
    sleep(1)
    print('3...')
    sleep(1)
    print('2...')
    sleep(1)
    print('1...')
    exit()

    
if __name__ == "__main__":
    start() 
           
    