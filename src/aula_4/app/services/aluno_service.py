from typing import List

from app.schemas.aluno import Aluno, AlunoCreate, AlunoUpdate


class AlunoService:
    def __init__(self):
        self._alunos = []
        self._contadores = {
            "GES": 0,
            "GEC": 0,
        }

    def listar(self) -> List[Aluno]:
        return self._alunos

    def buscar_por_id(self, aluno_id: str) -> Aluno | None:
        for aluno in self._alunos:
            if aluno.id == aluno_id:
                return aluno
        return None

    def criar(self, aluno_data: AlunoCreate) -> Aluno:
        matricula = self._gerar_matricula(aluno_data.curso)
        novo_aluno = Aluno(
            id=f"{aluno_data.curso}{matricula}",
            nome=aluno_data.nome,
            email=aluno_data.email,
            curso=aluno_data.curso,
            matricula=matricula,
        )
        self._alunos.append(novo_aluno)
        return novo_aluno

    def atualizar(self, aluno_id: str, aluno_data: AlunoUpdate) -> Aluno | None:
        aluno = self.buscar_por_id(aluno_id)
        if not aluno:
            return None

        if aluno_data.nome is not None:
            aluno.nome = aluno_data.nome

        if aluno_data.email is not None:
            aluno.email = aluno_data.email

        if aluno_data.curso is not None and aluno_data.curso != aluno.curso:
            matricula = self._gerar_matricula(aluno_data.curso)
            aluno.curso = aluno_data.curso
            aluno.matricula = matricula
            aluno.id = f"{aluno_data.curso}{matricula}"

        return aluno

    def deletar(self, aluno_id: str) -> bool:
        aluno = self.buscar_por_id(aluno_id)
        if aluno:
            self._alunos.remove(aluno)
            return True
        return False

    def resetar(self):
        self._alunos.clear()
        self._contadores = {
            "GES": 0,
            "GEC": 0,
        }

    def _gerar_matricula(self, curso: str) -> int:
        self._contadores[curso] += 1
        return self._contadores[curso]
