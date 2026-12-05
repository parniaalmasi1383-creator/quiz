questions:list[tuple[str,list[str],str]]=[
    ("what is the best country",["iran","germeny","itally","iraq"],"A"),
    ("what is the best car",["pars","206","207","mvm"],"B")
]
for question,optons,correct in questions:
    print(question)
    for optons in optons:
        print(optons)
    user_answer:str=input("your answer:")
    if user_answer==correct:
        print("yes that is correct")
    else:
        print("no")