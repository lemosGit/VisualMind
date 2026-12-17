# Recuperação e Montagem Automática de Partição NTFS (`/data`) no Linux

Este guia documenta todo o processo utilizado para diagnosticar, reparar e configurar a montagem automática de uma partição NTFS (`/data`) num ambiente Linux em Dual-Boot com o Windows.

---

## 1. Diagnóstico Inicial

Após reiniciar o sistema, as pastas da diretoria pessoal (`Documentos`, `Imagens`, `Projects`, `Transferências`, etc.) apresentavam um ícone de erro ("X" vermelho) por serem **links simbólicos** apontando para `/data`, que não estava montado.

### Comandos de verificação:
```bash
# Listar os links simbólicos e permissões na pasta pessoal
ls -la ~

# Listar todos os discos, partições, sistemas de ficheiros e UUIDs
lsblk -f
```

* **Partição identificada:** `/dev/nvme0n1p4`
* **UUID:** `6CAB1CD647A25BDB`
* **Sistema de ficheiros:** `ntfs`

---

## 2. Reparação do Sistema de Ficheiros NTFS

Ao tentar montar a partição, ocorreu um erro de super-bloco (`mau super-bloco em /dev/nvme0n1p4`), causado pelo bloqueio (*dirty bit* / hibernação / *journal*) deixado pelo Windows.

### Comandos executados:
```bash
# Instalar o ntfs-3g caso o utilitário ntfsfix não esteja disponível
sudo apt update && sudo apt install -y ntfs-3g

# Reparar inconsistências no $MFTMirr, limpar o dirty bit e esvaziar o journal
sudo ntfsfix /dev/nvme0n1p4
```

---

## 3. Correção do Ficheiro `/etc/fstab`

O driver moderno do kernel (`ntfs3`) recusa montar partições NTFS com histórico recente de inconsistências do Windows. A solução definitiva consistiu em alterar o tipo de sistema de ficheiros no `/etc/fstab` de `ntfs3` para `ntfs-3g`.

### Comandos executados:
```bash
# Criar uma cópia de segurança do ficheiro fstab antes de editar
sudo cp /etc/fstab /etc/fstab.bak

# Verificar a linha atual referente a /data no /etc/fstab
grep -n "/data" /etc/fstab

# Substituir o driver ntfs3 por ntfs-3g no /etc/fstab
sudo sed -i 's/ntfs3/ntfs-3g/' /etc/fstab
```

### Linha final configurada no `/etc/fstab`:
```text
UUID=6CAB1CD647A25BDB /data ntfs-3g uid=1000,gid=1000,umask=022,nofail 0 0
```

*(Caso precise de adicionar a linha do zero noutro sistema, utilize o comando abaixo)*:
```bash
echo "UUID=6CAB1CD647A25BDB /data ntfs-3g uid=1000,gid=1000,umask=022,nofail 0 0" | sudo tee -a /etc/fstab
```

---

## 4. Aplicação e Montagem

Após atualizar o `/etc/fstab`, foi necessário recarregar o gestor de serviços do sistema e montar todas as partições configuradas.

### Comandos executados:
```bash
# Recarregar as unidades do systemd para reconhecer o novo /etc/fstab
sudo systemctl daemon-reload

# Montar todas as partições configuradas no /etc/fstab
sudo mount -a
```

---

## 5. Verificação Final

Para garantir que a partição foi montada corretamente e que os ficheiros estão acessíveis:

```bash
# Listar o conteúdo montado em /data
ls -la /data

# Confirmar o ponto de montagem e o espaço disponível
df -h /data
```

---

## 6. Prevenção no Windows (Dual-Boot)

Para evitar que o Windows volte a bloquear a partição NTFS em futuros reinícios:
1. Abra o **Painel de Controlo** no Windows.
2. Aceda a **Opções de Energia** > **Escolher o que fazem os botões de alimentação**.
3. Clique em **Alterar definições que estão atualmente indisponíveis**.
4. Desmarque a opção **Ativar arranque rápido (recomendado)** e guarde as alterações.
