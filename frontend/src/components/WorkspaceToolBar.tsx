
import { Pencil, SquarePen, Trash2, ScanText } from 'lucide-react';

export type Tool = 'edit' | 'delete' | 'draw'| 'ocr' | null;

type ToolbarProperties = {
    activeTool: Tool;
    onToolChange: (tool: Tool) => void;
    canExtractText: boolean;
    onExtractText: () => void;
    isExtracting: boolean;
};

export function WorkspaceToolbar(props: ToolbarProperties) {
    return(
        <section className="editing-toolbar" aria-label="Editing tools">
            <button
                type="button"
                className={props.activeTool === 'edit' ? 'active' : ''}
                onClick={() => props.onToolChange(props.activeTool === 'edit' ? null : 'edit')}
                aria-label="Edit pin"
                title="Edit pin"
            >
                <SquarePen size={24} />
            </button>

            <button
                type="button"
                className={props.activeTool === 'delete' ? 'active' : ''}
                onClick={() => props.onToolChange(props.activeTool === 'delete' ? null : 'delete')}
                aria-label="delete pin"
                title="delete pin"
            >
                <Trash2 size={24} />
            </button>

            <button
                type="button"
                className={props.activeTool === 'draw' ? 'active' : ''}
                onClick={() => props.onToolChange(props.activeTool === 'draw' ? null : 'draw')}
                aria-label="draw pin"
                title="draw pin"
            >
                <Pencil size={24} />
            </button>

        </section>
    );
}
