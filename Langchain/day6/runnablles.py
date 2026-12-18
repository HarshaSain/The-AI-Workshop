from langchain_groq import ChatGroq
from pathlib import Path
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence , RunnableParallel, RunnablePassthrough,  RunnableBranch, RunnableLambda

root_dir = Path(__file__).resolve().parents[1]
load_dotenv(root_dir / ".env")

model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)
prompt1 = PromptTemplate(
    template='Write a joke about {topic}',
    input_variables=['topic']
)

parser = StrOutputParser()

promptE = PromptTemplate(
    template='Explain the following joke - {text}',
    input_variables=['text']
)
prompt2 = PromptTemplate(
    template='Generate a Linkedin post about {topic}',
    input_variables=['topic']
)
prompt4 = PromptTemplate(
    template='Summarize the following text \n {text}',
    input_variables=['text']
)

chain1 = RunnableSequence(prompt1, model, parser, promptE, model, parser)

print(chain1.invoke({'topic':'India'}))

#Parallel
print("This is ParallelRunnable")
parallel_chain = RunnableParallel({
    'tweet': RunnableSequence(prompt1, model, parser),
    'linkedin': RunnableSequence(prompt2, model, parser)
})

result = parallel_chain.invoke({'topic':'AI'})

print(result['tweet'])
print(result['linkedin'])

#PassThrough
joke_gen_chain = RunnableSequence(prompt1, model, parser)

parallel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'explanation': RunnableSequence(
        RunnableLambda(lambda x: {'text': x}),
        promptE,
        model,
        parser)
})

final_chain = RunnableSequence(joke_gen_chain, parallel_chain)

print(final_chain.invoke({'topic':'cricket'}))

#Branch
report_gen_chain = PromptTemplate(
    template='Write a detailed report about {topic}',
    input_variables=['topic']
) | model | parser

branch_chain = RunnableBranch(
    (lambda x: len(x.split())>30, prompt4 | model | parser),
    RunnablePassthrough()
)

final_chain = RunnableSequence(report_gen_chain, branch_chain)

print(final_chain.invoke({'topic':'Russia vs Ukraine'}))