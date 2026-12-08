from src.users import users
from src.average import average
from src.summary import summary
from utils.utils import evaluation

data = evaluation()

users(data)
average(data)
summary(data)