import logging

from Config.Env_Variable import Import_Env_Variable

if __name__ == '__main__':
	logging.basicConfig(
		level = logging.INFO,
		format = '[{levelname}]: {message}',
		style = '{'
	)

	if Import_Env_Variable():
		logging.info(msg = '処理が正常に終了しました。')
	else:
		raise RuntimeError('環境変数（.env）ファイルの読込に失敗しました。')