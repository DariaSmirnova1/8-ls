'''
#Задание1
import time
def load_page(url):
    time.sleep(1)
    return f"информация с {url}"
start=time.time()
for url in ["site-1","site-2","site-3"]:
    print(load_page(url))
print(f"Ушло {time.time()-start:.1f} c")
#данные с site-1
#данные с site-2
#данные с site-3
#Ушло 3.1 c

#Задание2
import threading
import time
def worker(thread_name,delay):
    print(f"поток {thread_name}: пауза {delay} c")
    time.sleep(delay)
    print(f"поток {thread_name} завершил работу")
t1=threading.Thread(target=worker,args=("A",5))
t2=threading.Thread(target=worker,args=("B",3))
t1.start()
t2.start()
t1.join()
t2.join()
print("Все потоки завершены")

#Задание3
import threading,time
counter=0
lock=threading.Lock()
def increase_counter():
    global counter
    for _ in range(1000000):
        with lock:
           # c=counter
           # time.sleep(0)
           # counter=c+1
           # counter+=1
threads=[threading.Thread(target=increase_counter) for _ in range(5)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print(counter)
#Lock- освобождение от блокировки

#Задание4-работа с очередью и потоком
import threading, queue,time
q=queue.Queue()
def producer():
    for i in range(5):
        print(f"Отправляю элемент {i}")
        time.sleep(0.1)
    q.put(None)
def consumer():
    while True:
        item=q.get()
        if item is None:
            break
        print(f"Элемент получен: {item}")
t_prod=threading.Thread(target=producer)
t_cons=threading.Thread(target=consumer)
t_prod.start()
t_cons.start()
t_prod.join()
t_cons.join()
#item - 0
#item - 1
#item - 2
#item - 3
#item - 4

#Задание5
import multiprocessing
def calculate_sum(n):
    print(f"Процесс считает для n={n}")
    total=sum(i*i for i in range(n))
    return total

if __name__== '__main__':
    p1=multiprocessing.Process(target=calculate_sum,args=(10000000,))
    p2=multiprocessing.Process(target=calculate_sum,args=(10000000,))
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    print("Оба процесса завершились")
# Не работает скорее всего из-за версии питона, в питоне онлайн все ок
#Проверка
print(f"Значение__name__:{__name__}")
if __name__=="__main__":
    print("Этот код выполнится только при прямом запуске файла")
else:
    print("Этот код выполнится толье=ко при импорте файла как модуля")

#Дз: multiprocessing.Queue -.Pipe -.Manager
#Задание6
import asyncio
#async def = корутина
#await = дождись завершения операции, а на время ожидания отпусти управления
async def fetch_data(id):
    print(f"Загрузка началась: {id}")
    await asyncio.sleep(2)
    print(f"Загрузка завершена: {id}")
    return f"Результат {id}"
async def main():
    task1=asyncio.create_task(fetch_data(1))
    task2=asyncio.create_task(fetch_data(2))
    print("Задачи запущены")
    result1=await task1
    result2=await task2
    print(f"Получены результаты {result1},{result2}")
asyncio.run(main())
'''  
#Задание7
import asyncio,time,aiohttp
async def fetch(session,url):
    async with session.get(url) as response:
        return await response.text()
async def fetch_all(urls):
    async with aiohttp.ClientSession() as session:
        tasks=[fetch(session,url) for url in urls]
        results= await asyncio.gather(*tasks)
        return results
urls=[
    'https://python.org',
    'https://yandex.ru',
    'https://lenta.ru']
start=time.time()
results=asyncio.run(fetch_all(urls))
end=time.time()
print(f"Получение {len(urls)} страниц заняло {end-start:.2f} c")
#Загрузка 3 заняла 0.33 c




















