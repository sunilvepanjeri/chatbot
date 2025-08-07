from abc import ABC, abstractmethod



class Responder(ABC):


    def generate_response(self, text):

        openai_call = self.generative_responder()