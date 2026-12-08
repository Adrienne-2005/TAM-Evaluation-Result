from src.participants import participants
from src.average import average
from src.summary import summary
from utils.utils import evaluation

data = evaluation()

participants(data)
average(data)
summary(data)