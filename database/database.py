#(©)CodeXBotz

import pymongo, os, uuid
from config import DB_URI, DB_NAME

dbclient = pymongo.MongoClient(DB_URI)
database = dbclient[DB_NAME]
user_data = database['users']
batches_data = database['batches']

async def present_user(user_id : int):
    found = user_data.find_one({'_id': user_id})
    return bool(found)

async def add_user(user_id: int):
    user_data.insert_one({'_id': user_id})
    return

async def full_userbase():
    user_docs = user_data.find()
    user_ids = []
    for doc in user_docs:
        user_ids.append(doc['_id'])
        
    return user_ids

async def del_user(user_id: int):
    user_data.delete_one({'_id': user_id})
    return

async def save_batch(msg_ids: list) -> str:
    batch_id = uuid.uuid4().hex[:10]
    batches_data.insert_one({
        '_id': batch_id,
        'msg_ids': list(msg_ids)
    })
    return batch_id

async def get_batch(batch_id: str) -> list:
    doc = batches_data.find_one({'_id': batch_id})
    if doc and isinstance(doc.get('msg_ids'), list):
        return doc['msg_ids']
    return []
