from app.db.connection import get_connection


class AlunoService:
    async def listar(self):
        conn = await get_connection()
        try:
            rows = await conn.fetch("SELECT * FROM alunos ORDER BY curso, matricula")
            return [dict(row) for row in rows]
        finally:
            await conn.close()

    async def buscar_por_id(self, aluno_id: str):
        conn = await get_connection()
        try:
            row = await conn.fetchrow("SELECT * FROM alunos WHERE id=$1", aluno_id)
            return dict(row) if row else None
        finally:
            await conn.close()

    async def criar(self, aluno):
        conn = await get_connection()
        try:
            async with conn.transaction():
                matricula = await self._gerar_matricula(conn, aluno.curso)
                aluno_id = f"{aluno.curso}{matricula}"
                row = await conn.fetchrow(
                    """
                    INSERT INTO alunos (id, nome, email, curso, matricula)
                    VALUES ($1, $2, $3, $4, $5)
                    RETURNING *
                    """,
                    aluno_id,
                    aluno.nome,
                    aluno.email,
                    aluno.curso,
                    matricula,
                )
                return dict(row)
        finally:
            await conn.close()

    async def atualizar(self, aluno_id: str, aluno):
        conn = await get_connection()
        try:
            async with conn.transaction():
                atual = await conn.fetchrow("SELECT * FROM alunos WHERE id=$1", aluno_id)
                if not atual:
                    return None

                novo_curso = aluno.curso or atual["curso"]
                nova_matricula = atual["matricula"]
                novo_id = atual["id"]

                if aluno.curso is not None and aluno.curso != atual["curso"]:
                    nova_matricula = await self._gerar_matricula(conn, aluno.curso)
                    novo_id = f"{aluno.curso}{nova_matricula}"

                row = await conn.fetchrow(
                    """
                    UPDATE alunos
                    SET id=$1,
                        nome=COALESCE($2, nome),
                        email=COALESCE($3, email),
                        curso=$4,
                        matricula=$5
                    WHERE id=$6
                    RETURNING *
                    """,
                    novo_id,
                    aluno.nome,
                    aluno.email,
                    novo_curso,
                    nova_matricula,
                    aluno_id,
                )
                return dict(row) if row else None
        finally:
            await conn.close()

    async def deletar(self, aluno_id: str):
        conn = await get_connection()
        try:
            result = await conn.execute("DELETE FROM alunos WHERE id=$1", aluno_id)
            return result == "DELETE 1"
        finally:
            await conn.close()

    async def resetar(self):
        conn = await get_connection()
        try:
            await conn.execute("TRUNCATE TABLE alunos")
            await conn.execute(
                """
                UPDATE curso_sequencias
                SET proxima_matricula = 1
                WHERE curso IN ('GES', 'GEC')
                """
            )
        finally:
            await conn.close()

    async def _gerar_matricula(self, conn, curso: str):
        row = await conn.fetchrow(
            """
            UPDATE curso_sequencias
            SET proxima_matricula = proxima_matricula + 1
            WHERE curso=$1
            RETURNING proxima_matricula - 1 AS matricula
            """,
            curso,
        )
        return row["matricula"]
