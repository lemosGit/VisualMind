# Recuperação e Montagem Automática de Partição NTFS (`/data`) no Linux

Guia de resolução para quando uma partição partilhada (Dual-Boot Windows/Linux) deixa de montar após o reinício devido a bloqueio do sistema de ficheiros NTFS (*dirty bit* / hibernação do Windows) e incompatibilidade com o driver `ntfs3`.

---

## Diagnóstico

1. **Atalhos quebrados na pasta pessoal:** As pastas (`Documentos`, `Imagens`, `Projects`, `Transferências`, etc.) são links simbólicos apontando para `/data`, que se encontrava desmontado.
2. **Erro de super-bloco (`mau super-bloco`):** O driver moderno do kernel (`ntfs3`) recusa montar partições NTFS que tenham inconsistências no `$MFTMirr` ou no registo (*journal*) deixadas pelo Windows.
3. **Solução:** Reparar o estado da partição com `ntfsfix` e alterar o driver de montagem no `/etc/fstab` de `ntfs3` para `ntfs-3g`.

---

## Passo a Passo da Resolução

### 1. Identificar a partição e o UUID
Listar os discos e sistemas de ficheiros para localizar a partição de dados:

```bash
lsblk -f
