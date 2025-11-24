import os
from vllm import LLM, SamplingParams


class ModelRunner:
    def __init__(self):
        self.llm = None
        self.model_name = os.getenv("MODEL_NAME", "mistralai/Mistral-7B-Instruct-v0.3")
        
    def load_model(self):
        """lazy load the model on first use"""
        if self.llm is None:
            try:
                self.llm = LLM(model=self.model_name, max_model_len=4096)
            except Exception as e:
                raise RuntimeError(f"failed to load model {self.model_name}: {str(e)}")
    
    def generate(self, prompt: str) -> str:
        """send prompt to model and return generated text"""
        if self.llm is None:
            self.load_model()
        
        sampling_params = SamplingParams(
            temperature=0.7,
            top_p=0.95,
            max_tokens=1024,
        )
        
        outputs = self.llm.generate([prompt], sampling_params)
        return outputs[0].outputs[0].text


# global instance
model_runner = ModelRunner()

