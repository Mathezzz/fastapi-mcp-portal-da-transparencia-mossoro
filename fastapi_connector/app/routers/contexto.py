from fastapi import APIRouter, Response

router = APIRouter(prefix="/contexto", tags=["Contexto"])

TEXTO_GLOSSARIO_ORCAMENTARIO = """# Glossário e Guia de Contexto Orçamentário - Mossoró/RN

Este documento fornece conceitos fundamentais sobre a administração financeira e execução orçamentária pública do Município de Mossoró/RN, destinado à injeção na janela de contexto de Agentes de IA.

---

## 1. Fases da Despesa Pública

Na administração pública brasileira (Lei 4.320/1964), a execução da despesa municipal ocorre estritamente em três fases consecutivas:

1. **Empenho**:
   - É o ato emanado da autoridade competente que cria para o município a obrigação de pagamento pendente ou não de satisfação de condição.
   - Consiste na reserva prévia de dotação orçamentária para garantir o pagamento de um fornecedor ou serviço contratado.
   - *Terminologia:* "Valor Empenhado" é o montante total reservado para aquele contrato ou compra.

2. **Liquidação**:
   - É a verificação do direito adquirido pelo credor. Baseia-se em títulos e documentos comprobatórios do respectivo crédito (notas fiscais, atestado de prestação do serviço ou entrega do bem).
   - Significa que o produto foi entregue ou a obra foi executada e atestada pela prefeitura.
   - *Terminologia:* "Valor Liquidado" é o montante do serviço efetivamente prestado e aprovado.

3. **Pagamento**:
   - É a emissão da ordem de pagamento e transferência financeira para a conta do fornecedor/credor.
   - Ocorre somente após a regular liquidação da despesa.
   - *Terminologia:* "Valor Pago" é o montante financeiro efetivamente desembolsado pela tesouraria municipal.

---

## 2. Modalidades de Licitação Mais Comuns em Mossoró/RN

- **Pregão Eletrônico (PE)**: Modalidade para aquisição de bens e serviços comuns, cujo critério de julgamento é o menor preço. Realizado de forma online.
- **Concorrência (CC)**: Utilizada para obras de engenharia de grande porte e compras de grande valor.
- **Dispensa de Licitação (DISP)**: Hipóteses autorizadas por lei em que a licitação é dispensada (ex: emergências, compras de pequeno valor).
- **Inexigibilidade (INEX)**: Ocorre quando há inviabilidade de competição (ex: contratação de artista consagrado ou fornecedor exclusivo).

---

## 3. Principais Fontes de Receita Municipal

- **IPTU**: Imposto Predial e Territorial Urbano (arrecadação própria).
- **ISS / ISSQN**: Imposto Sobre Serviços de Qualquer Natureza (arrecadação própria).
- **FPM**: Fundo de Participação dos Municípios (repasse da União).
- **ICMS (Cota-Parte)**: Repasse de tributo estadual pelo Governo do Estado do RN.
- **Fundeb**: Fundo de Manutenção e Desenvolvimento da Educação Básica.

---

## 4. Recomendações para Agentes de IA ao Analisar Dados de Mossoró/RN

- Sempre observe o campo `exercicio` (ano orçamentário).
- Ao comparar orçamentos, lembre-se de que o **Valor Empenhado** pode ser superior ao **Valor Pago** se houver liquidação ou pagamento pendente até o encerramento do ano orçamentário (Restos a Pagar).
"""

@router.get(
    "/termos-orcamentarios",
    response_class=Response,
    operation_id="obter_contexto_termos_orcamentarios",
    summary="Retorna um texto explicativo em Markdown contendo o glossário e normas orçamentárias de Mossoró/RN para injetar no contexto da IA"
)
def obter_contexto_termos_orcamentarios() -> Response:
    """
    **Uso do Agente de IA:**
    Chame esta ferramenta caso precise entender ou explicar os conceitos orçamentários do município de Mossoró/RN,
    tais como a diferença entre Empenho, Liquidação e Pagamento, modalidades de licitação ou principais fontes de receita municipal.

    Retorna um texto formatado em Markdown pronto para injeção em contexto de raciocínio.
    """
    return Response(content=TEXTO_GLOSSARIO_ORCAMENTARIO, media_type="text/markdown; charset=utf-8")
