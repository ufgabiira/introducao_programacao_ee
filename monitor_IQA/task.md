# Monitoramento de Qualidade do Ar em Zonas Urbanas

A Secretaria de Meio Ambiente de uma grande metrópole instalou sensores de qualidade do ar em uma região dividida em uma grade de 4 zonas (linhas) por 4 setores (colunas). Cada sensor mede o Índice de Qualidade do Ar (IQA) em tempo real.

Para auxiliar a equipe de fiscalização a tomar decisões rápidas sobre alertas ambientais e restrições de tráfego, você foi contratado para desenvolver um módulo de análise desses dados.

## Enunciado da Questão

Escreva um programa que leia os valores do Índice de Qualidade do Ar (números inteiros) de uma matriz 4 × 4, representando os 16 sensores instalados na cidade. O programa deve processar esses dados utilizando obrigatoriamente as seguintes funções:

1. classificar_sensor(valor): Recebe o valor inteiro de um único sensor e retorna uma string (ou caractere) indicando a situação daquele ponto específico:
    - "BOA" se o valor estiver entre 0 e 50 (inclusive).
    - "MODERADA" se o valor estiver entre 51 e 100 (inclusive).
    - "RUIM" se o valor for maior que 100.
2. analisar_zona(matriz, linha): Recebe a matriz completa e o índice de uma zona (linha de 0 a 3), calcula a média aritmética dos 4 sensores daquela zona e imprime o status geral da zona utilizando estruturas condicionais (if / else):
    - Se a média for maior que 80, exibir: Zona X: ALERTA VERMELHO (Media: Y.YY)
    - Caso contrário, se algum sensor individual daquela zona tiver valor maior que 120 (mesmo que a média seja menor ou igual a 80), exibir: Zona X: PICO ISOLADO DETECTADO (Media: Y.YY)
    - Caso contrário, exibir: Zona X: SITUACAO NORMAL (Media: Y.YY)

## Esquema de Entrada e Saída

### Entrada

• 16 números inteiros não negativos, dispostos em 4 linhas com 4 valores cada (separados por espaço), representando as leituras dos sensores na matriz 4 × 4.

### Saída

1. Uma matriz 4 × 4 de texto exibindo a classificação individual de cada sensor (BOA, MODERADA ou RUIM), gerada através da chamada da função classificar_sensor.
2. Uma linha em branco.
3. O relatório de status de cada uma das 4 zonas (de 0 a 3), gerado através da chamada da função analisar_zona, com a média formatada com duas casas decimais.
