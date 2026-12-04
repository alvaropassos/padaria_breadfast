
from django.shortcuts import render
from urllib.parse import quote


def inicio(request):
    return render(request, 'loja/index.html')


def cardapio(request):

    produtos = [
        {
            'nome': 'Pão Francês',
            'descricao': 'Pão fresquinho e crocante.',
            'preco': 'R$ 0,80',
            'icone': '🥖'
        },
        {
            'nome': 'Pão de Queijo',
            'descricao': 'Delicioso pão de queijo quentinho.',
            'preco': 'R$ 3,50',
            'icone': '🧀'
        },
        {
            'nome': 'Croissant',
            'descricao': 'Massa leve e amanteigada.',
            'preco': 'R$ 7,00',
            'icone': '🥐'
        },
        {
            'nome': 'Bolo de Cenoura',
            'descricao': 'Bolo fofinho com cobertura de chocolate.',
            'preco': 'R$ 6,00',
            'icone': '🍰'
        },
        {
            'nome': 'Coxinha',
            'descricao': 'Coxinha crocante com recheio de frango.',
            'preco': 'R$ 7,00',
            'icone': '🥟'
        },
        {
            'nome': 'Café',
            'descricao': 'Café quentinho para acompanhar seu lanche.',
            'preco': 'R$ 4,00',
            'icone': '☕'
        },
    ]


    numero_whatsapp = '5561996782504'

    
    for produto in produtos:
        mensagem = f"Olá! Gostaria de pedir: {produto['nome']}."

        produto['link_whatsapp'] = (
            f"https://wa.me/{numero_whatsapp}?text={quote(mensagem)}"
        )

    return render(
        request,
        'loja/cardapio.html',
        {'produtos': produtos}
    )
