
import ollama
from hr.config import Config


class LLMHelper:

    @staticmethod
    def chat(messages):
        return ollama.chat(
            model=Config.LLM_MODEL,
            messages=messages,
            stream=True
        )

    @staticmethod
    async def get_candidate_name(context):
        response = ollama.chat(
            model=Config.LLM_MODEL,
            messages=[
                {
                    "role": "user",
                    "content": f"""
                    Dato il seguente contesto individua il nome e
                    cognome del candidato e ritorna solo il nome
                    e cognome del candidato. Quello che sto per
                    fornirti è l'inizio del curriculum vitae
                    del candidato: {context}
                    """
                }
            ]
        )

        return response["message"]["content"]

    @staticmethod
    def create_prompt(context, question, candidate_name):
        return f"""
            Dato il seguente contesto:
            [[[
            {context}
            ]]].
            Rispondi alla domanda dell'utente: [[[ {question}]]].
            Spiega che nel file individuato c'è il profilo più adatto.
            Assicurati di nominare il nome dei file.
            Assicurati di indicare il nome del candidato: [[[ {candidate_name} ]]].
            Argomenta la scelta utilizzando il contenuto del testo individuato nel contesto.
            Se non trovi corrispondenza in nessun CV non inventare.
        """
