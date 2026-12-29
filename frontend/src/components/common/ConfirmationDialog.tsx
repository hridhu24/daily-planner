import './ConfirmationDialog.css'
import Modal from './Modal'
import Button from './Button'

interface ConfirmationDialogProps {
  open: boolean
  title: string
  message: string
  confirmLabel?: string
  cancelLabel?: string
  onConfirm: () => void
  onCancel: () => void
  destructive?: boolean
}

function ConfirmationDialog({
  open,
  title,
  message,
  confirmLabel = 'Confirm',
  cancelLabel = 'Cancel',
  onConfirm,
  onCancel,
  destructive = false,
}: ConfirmationDialogProps) {
  return (
    <Modal
      open={open}
      title={title}
      onClose={onCancel}
      footer={
        <>
          <Button variant="secondary" onClick={onCancel}>
            {cancelLabel}
          </Button>

          <Button
            variant="primary"
            onClick={onConfirm}
            className={destructive ? 'confirmation-dialog__destructive' : ''}
          >
            {confirmLabel}
          </Button>
        </>
      }
    >
      <p className="confirmation-dialog__message">{message}</p>
    </Modal>
  )
}

export default ConfirmationDialog
