import streamlit as st
import pandas as pd
import numpy as np
import time
from transformers import pipeline
import datetime
import random as rd
import altair as alt
import re
import graphviz



st.title("Statistical fundaments of models of sequence evolution")
st.subheader("Modelos de Markov e o livre arbítrio")

st.text("Modelos de Markov são uma classe de modelos estocásticos com alta aplicabilidade no mundo moderno. De fato, estes modelos podem ser \
utilizados para prever diversos eventos naturais, como mudanças climáticas, ou em algoritmos de pesquisa na web como o Google. Para compreender modelos de Morkov, \
primeiramente é necessário entender um fenômeno chamado de lei dos grandes números.")

st.text('A lei dos grandes descreve uma tendência de que dado um número grande o suficiente de repetições, a frequência média das repetições deve se aproximar de uma frequência esperada.')

st.text("Nós podemos observar a lei dos grandes números de forma bastante expressiva em um jogo de cara ou coroa. Em um jogo honesto, a chance de se obter cara ou coroa \
é de 50%. Porém, após poucas repetições é esperado que haja um grande desvio dessa frequência esperada. À medida que o número de repetições aumenta, é possível \
observar que as frequências obtidas se aproximem da frequência de 50% esperada")

@st.fragment
@st.cache_data
def coint_flip_simulation(number):
    plot_placeholder = st.empty()
    c_counter = {'Heads': 0, 'Tails': 0}
    c = 0

    while c < number:
        c += 1
        d = rd.choice(['Heads', 'Tails'])
        if d == 'Heads':
            c_counter['Heads'] += 1
        elif d == 'Tails':
            c_counter['Tails'] += 1 

        f = {'Heads': (c_counter['Heads']/c)*100, 'Tails': (c_counter['Tails']/c)*100}
        b = pd.DataFrame.from_dict(f, orient='index', columns=['Count']).reset_index().rename(columns={'index':'Side'})

        # Definindo cores específicas
        color_scale = alt.Scale(domain=['Heads', 'Tails'], range=['#1f77b4', '#ff7f0e'])

        chart = alt.Chart(b).mark_bar().encode(
            x='Side',
            y=alt.Y('Count', scale=alt.Scale(domain=[0, 100])),
            color=alt.Color('Side', scale=color_scale)
        ).properties(
            width=200,
            height=300
        ).configure_axis(
            labelFontSize=12,
            titleFontSize=14
        ).configure_title(
            fontSize=16
        )
    
        plot_placeholder.altair_chart(chart, use_container_width=True)
        time.sleep(0.01)  # Simula um atraso de 100ms



with st.form('Coin flip simulation'):

    st.subheader('Number of flips')

    row1 = st.columns(2)
    
    number = st.number_input("Insert the number of flips", min_value=0, max_value=10000, value=0, step=1)

    st.form_submit_button('Flip coins')

    coint_flip_simulation(number)


st.text('A lei dos grandes números foi proposta por  Girolamo Cardano e posteriormente demonstrada empiricamente \
por Jacob Bernoulli e o fundamento da estatística moderna. Contudo, esta propriedade era atribuída apenas para eventos \
independentes, como a um jogo de cara ou coroa. Em eventos independentes, o estado atual não influencia o estado seguinte.')

st.text('Durante a revolução Russa de 1905, a grande tensão entre czaristas e socialistas levou o matemático Pavel Nekrasov \
a argumentar que a lei dos grandes números seria um argumento a favor do livre arbítrio dado por Deus. Andrey Markov, um ateu \
socialista, demonstrou que a lei dos grandes números também pode ser obtida a partir de eventos independentes, e portanto não o \
raciocínio de Nekrasov era inválido.')

st.text('Markov observou que em muitas línguas, há um padrão na distribuição de consoantes e vogais. Por exemplo, no portugues, \
muitas sílabas são formadas por uma consoante seguida por uma vogal. Markov então, utilizou 2 mil caracteres do clássico livro \
da literatura russa: Eugene Onegin, escrito por Alexander Pushkin. Na atividade seguinte, nós vamos recriar o raciocínio de Markov.')

st.text('Começo copiando e colando um trecho de texto qualquer da internet. Não precisa ser Eugene Onegin.')


@st.fragment()
@st.cache_data
def character_counter(text):
    letter_dic = {'A' : 'Vowel',
        'B' : 'Consonant',
        'C' : 'Consonant',
        'D' : 'Consonant',
        'E' : 'Vowel',
        'F' : 'Consonant',
        'G' : 'Consonant',
        'H' : 'Consonant',
        'I' : 'Vowel',
        'J' : 'Consonant',
        'K' : 'Consonant',
        'L' : 'Consonant',
        'M' : 'Consonant',
        'N' : 'Consonant',
        'O' : 'Vowel',
        'P' : 'Consonant',
        'Q' : 'Consonant',
        'R' : 'Consonant',
        'S' : 'Consonant',
        'T' : 'Consonant',
        'U' : 'Vowel',
        'V' : 'Consonant',
        'W' : 'Consonant',
        'X' : 'Consonant',
        'Y' : 'Consonant',
        'Z' : 'Consonant'
        }

    letter_vc_counter = {'Vowel': 0, 'Consonant': 0}
    total_letters = 0
    for letter in text.upper():
        if letter in letter_dic:
            letter_vc_counter[letter_dic[letter]] += 1
            total_letters += 1

    letter_vc_frequencies = {'Vowel': letter_vc_counter['Vowel']/total_letters, 'Consonant':letter_vc_counter['Consonant']/total_letters}
    return letter_vc_frequencies

@st.fragment()
@st.cache_data
def dependant_counts(text):
    letter_dic = {'A' : 'Vowel',
        'B' : 'Consonant',
        'C' : 'Consonant',
        'D' : 'Consonant',
        'E' : 'Vowel',
        'F' : 'Consonant',
        'G' : 'Consonant',
        'H' : 'Consonant',
        'I' : 'Vowel',
        'J' : 'Consonant',
        'K' : 'Consonant',
        'L' : 'Consonant',
        'M' : 'Consonant',
        'N' : 'Consonant',
        'O' : 'Vowel',
        'P' : 'Consonant',
        'Q' : 'Consonant',
        'R' : 'Consonant',
        'S' : 'Consonant',
        'T' : 'Consonant',
        'U' : 'Vowel',
        'V' : 'Consonant',
        'W' : 'Consonant',
        'X' : 'Consonant',
        'Y' : 'Consonant',
        'Z' : 'Consonant'
    }

    ind_counter = 0
    dep_counter = {'VV': 0, 'VC': 0, 'CV': 0, 'CC': 0}
    text1 = re.sub(r'[^a-zA-Z]', '', text).upper()
    for i in text1:
        handle = ''
        for j in text1[ind_counter:ind_counter+2]:
            if j in letter_dic:
                if letter_dic[j] == 'Vowel':
                    handle += 'V'
                elif letter_dic[j] == 'Consonant':
                    handle += 'C'
        if handle == 'VV':
            dep_counter['VV'] += 1
        elif handle == 'VC':
            dep_counter['VC'] += 1
        elif handle == 'CV':
            dep_counter['CV'] += 1
        elif handle == 'CC':
            dep_counter['CC'] += 1
        
        ind_counter += 1
    dep_counter_frequencies = {'VV': dep_counter['VV']/ind_counter, 
                               'VC': dep_counter['VC']/ind_counter, 
                               'CV': dep_counter['CV']/ind_counter, 
                               'CC': dep_counter['CC']/ind_counter}
    
    return dep_counter_frequencies

with st.form('Chracter counter'):
    row1 = st.columns(2)
    text_input = row1[0].text_area("Insert a text to count characters", value='Eu gosto de Gatos e Cachorros', height=200)
    row1[1].dataframe(pd.DataFrame.from_dict(character_counter(text_input), orient='index', columns=['Frequency']))
    st.form_submit_button('Calculate frequencies')
    
    
    row2 = st.columns(2)
    let_freq = character_counter(text_input)
    row2[1].dataframe(pd.DataFrame.from_dict({'VV' : let_freq['Vowel'] * let_freq['Vowel'], 'VC' : let_freq['Vowel'] * let_freq['Consonant'], 'CV' : let_freq['Consonant'] * let_freq['Vowel'],'CC' : let_freq['Consonant'] * let_freq['Consonant']}, orient='index', columns=['Expected frequency']))
    
    
    row3 = st.columns(2)
    row3[1].dataframe(pd.DataFrame.from_dict(dependant_counts(text_input), orient='index', columns=['Empirical frequency']))


    graph = graphviz.Digraph()
    graph.attr(rankdir="LR")
    graph.attr(label="Transition prababilities", labelloc="t", fontsize="10")

    transitions_rates = {'VV' : (dependant_counts(text_input)['VV']/let_freq['Vowel']),
                         'VC' : 1 - dependant_counts(text_input)['VV']/let_freq['Vowel'],
                         'CC' : (dependant_counts(text_input)['CC']/let_freq['Consonant']),
                         'CV' : 1 - dependant_counts(text_input)['CC']/let_freq['Consonant']}






    graph.edge('V', 'V', label=str(round(transitions_rates['VV'], 4)))
    graph.edge('V', 'C', label=str(round(transitions_rates['VC'], 4)))
    graph.edge('C', 'V', label=str(round(transitions_rates['CV'], 4)))
    graph.edge('C', 'C', label=str(round(transitions_rates['CC'], 4)))
    
    row3[0].graphviz_chart(graph)


    empirical = dependant_counts(text_input)

    df_empirical = (
        pd.DataFrame.from_dict(empirical, orient="index", columns=["Frequency"])
        .reset_index()
        .rename(columns={"index": "Transition"})
    )

    color_scale = alt.Scale(
        domain=['VV', 'VC', 'CV', 'CC'],
        range=['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728']
    )

    chart = (
        alt.Chart(df_empirical)
        .mark_bar()
        .encode(
            x=alt.X("Transition:N", title="Transition"),
            y=alt.Y("Frequency:Q", title="Empirical Frequency", scale=alt.Scale(domain=[0, 1])),
            color=alt.Color("Transition:N", scale=color_scale)
        )
        .properties(width=300, height=300, title="Dependent Letter Frequencies")
        .configure_axis(labelFontSize=12, titleFontSize=14)
        .configure_title(fontSize=16, fontWeight='bold', anchor='middle', align='center')
    )

    st.altair_chart(chart, use_container_width=True)






# Example transition rates

# Dependant counts function
def dependant_counts(sequence):
    counts = {'VV':0, 'VC':0, 'CV':0, 'CC':0}
    for i in range(len(sequence)-1):
        pair = sequence[i] + sequence[i+1]
        if pair in counts:
            counts[pair] += 1
    total = sum(counts.values())
    freqs = {k: v/total if total>0 else 0 for k,v in counts.items()}
    return freqs

def randon_letter_generator(number, transition_dict):
    plot_placeholder = st.empty()  # Chart placeholder

    seed = rd.choice(['V', 'C'])
    sequence = seed

    for i in range(number):
        # Choose next letter
        if seed == 'V':
            to_add = ['V', 'C']
            probs = [transition_dict['VV'], transition_dict['VC']]
        else:
            to_add = ['C', 'V']
            probs = [transition_dict['CC'], transition_dict['CV']]

        probs = np.array(probs) / np.sum(probs)
        seed = np.random.choice(to_add, p=probs)
        sequence += seed

        # Calculate frequencies dynamically
        frequencies = dependant_counts(sequence)
        df_empirical = (
            pd.DataFrame.from_dict(frequencies, orient="index", columns=["Frequency"])
            .reset_index()
            .rename(columns={"index": "Transition"})
        )

        color_scale = alt.Scale(domain=['VV', 'VC', 'CV', 'CC'],
                                range=['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728'])

        chart = (
            alt.Chart(df_empirical)
            .mark_bar()
            .encode(
                x=alt.X("Transition:N", title="Transition"),
                y=alt.Y("Frequency:Q", title="Empirical Frequency", scale=alt.Scale(domain=[0, 1])),
                color=alt.Color("Transition:N", scale=color_scale)
            )
            .properties(width=400, height=300, title="Dependent Letter Frequencies")
            .configure_axis(labelFontSize=12, titleFontSize=14)
            .configure_title(fontSize=16, fontWeight='bold', anchor='middle', align='center')
        )

        plot_placeholder.altair_chart(chart, use_container_width=True)
        time.sleep(0.005)  # Controls animation speed

# Streamlit form
with st.form('Random letter generator'):

    st.subheader('Number of interactions')
    number = st.number_input("Insert number of letters to generate", min_value=0, max_value=10000, value=50, step=1)
    submitted = st.form_submit_button('Generate letters')
    if submitted:
        randon_letter_generator(number, transitions_rates)