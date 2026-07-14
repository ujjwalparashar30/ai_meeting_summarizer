from utils.audioProcessing import process_input
from core.transcriber import transcribe_all

source = "https://www.youtube.com/watch?v=c7uPmLt_VWQ"

chunks = process_input(source)
print(transcribe_all(chunks))
