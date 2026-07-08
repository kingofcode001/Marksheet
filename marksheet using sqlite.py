import sqlite3
sqlite3.connect('marksheet.db',timeout=10)
con=sqlite3.connect('marksheet.db')
'''
cursor=con.cursor()
cursor.execute('create table exam(Id int primary key,name text,age int,gender text)')
'''

def insert(Id,name,age,gender):
    qry="insert into exam(Id,name,age,gender) values(?,?,?,?)"
    con.execute(qry,(Id,name,age,gender))
    con.commit() 
    print('It is successfully inserted')

def update(Id, name, age, gender):
    qry = 'UPDATE exam SET name=?, age=?, gender=? WHERE Id=?'
    con.execute(qry, (name, age, gender, Id))
    con.commit()
    print('It is successfully updated')

def delete(Id):
    qry='delete from exam where Id=?'
    con.execute(qry, (Id,))
    con.commit()
    print('It is succesfully seleted')

def select():
    qry='select * from exam'
    a=con.execute(qry)
    for i in a:
        print(i)
    print('It is successfully selected')

def ans():
    print('Choose the following choice')
    print('1.insert the data')
    print('2.update the data')
    print('3.delete the data')
    print('4.select the data')
    print('5.exit')
    choice=int(input('Enter the choice= '))

    if choice==1:
        Id=int(input('enter the id= '))
        name=input('enter the name= ')
        age=int(input('enter the age= '))
        gender=input('enter the gender= ')
        insert(Id,name,age,gender)
    elif choice==2:
        Id=int(input('enter the id to be updateded= '))
        name=input('enter the name= ')
        age=int(input('enter the age= '))
        gender=input('enter the gender= ')
        update(Id,name,age,gender)
    elif choice==3:
        Id=int(input('enter the id to be deleted= '))
        delete(Id)
    elif choice==4:
        select()
    elif choice==5:
        print('exit')
        con.close()
        quit()
    else:
        print('invalid input')


while True:
    ans()

   





















