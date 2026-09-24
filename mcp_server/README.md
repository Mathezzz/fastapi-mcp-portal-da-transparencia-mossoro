# Servidor Nativo MCP (Model Context Protocol) - Mossoró/RN

Este projeto implementa um **Servidor MCP Nativo** utilizando o SDK oficial da Anthropic (`mcp.server.fastmcp.FastMCP`), expondo dados de transparência pública, receitas, despesas, obras e matérias legislativas da Prefeitura e Câmara Municipal de Mossoró/RN.

---

## ⚡ Diferenciais do Protocolo MCP vs OpenAPI REST

| Recurso | FastAPI (OpenAPI Tools) | Servidor MCP Nativo (`FastMCP`) |
| :--- | :--- | :--- |
| **Protocolo** | HTTP REST NATIVO (`/openapi.json`) | Model Context Protocol (MCP) |
| **Mecanismo de Ferramentas** | Interpretação dinâmica do OpenAPI | Decoradores nativos `@mcp.tool()` |
| **Recursos de Contexto** | Endpoints HTTP (`/contexto/...`) | `@mcp.resource("contexto://...")` nativos |
| **Transporte** | HTTP REST | `stdio` (IDE/Claude Desktop) ou `sse` (Server-Sent Events) |
| **Integração** | Exige cliente HTTP/REST | Nativo em Claude Desktop, Cursor, LangChain MCP |

---

## 🛠️ Ferramentas & Recursos Disponíveis

### MCP Resources (`@mcp.resource`)
- `contexto://termos-orcamentarios`: Injeta o glossário orçamentário oficial diretamente no contexto da IA.

### MCP Tools (`@mcp.tool`)
1. `consultar_receitas_municipais`
2. `consultar_receita_detalhada`
3. `obter_analise_receita`
4. `obter_comparativo_receita_despesa`
5. `consultar_empenhos_despesas`
6. `obter_analise_despesa`
7. `obter_auditoria_despesa`
8. `obter_maiores_credores`
9. `obter_despesa_por_funcao`
10. `obter_despesa_por_secretaria`
11. `listar_processos_licitatorios`
12. `listar_contratos_municipais`
13. `listar_obras_publicas`
14. `consultar_materias_sapl_vereadores`
15. `obter_contexto_termos_orcamentarios`
16. `obter_data_hora_atual`

---

## ⚙️ Como Executar e Configurar

### 1. Testes Automatizados
```bash
python -m pytest -v
```

### 2. Configuração no Claude Desktop (`claude_desktop_config.json`)
Para conectar o Claude Desktop diretamente ao servidor MCP:

```json
{
  "mcpServers": {
    "transparencia-mossoro": {
      "command": "python",
      "args": [
        "C:\\Users\\ander\\python\\fastapi-mcp-portal-da-transparencia-mossoro\\mcp_server\\server.py"
      ]
    }
  }
}
```

### 3. Rodar via linha de comando
```bash
python server.py
```
