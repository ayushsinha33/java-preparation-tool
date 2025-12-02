import React from 'react';
import CodeBlock from './CodeBlock';

const ContentRenderer = ({ content }) => {
  if (!content || content.length === 0) {
    return (
      <div className="text-center py-12 text-slate-400">
        <p>Select a topic from the sidebar to view content</p>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {content.map((item, index) => {
        switch (item.type) {
          case 'text':
            return (
              <p
                key={index}
                className="text-slate-700 leading-relaxed text-base"
              >
                {item.value}
              </p>
            );

          case 'code':
            return (
              <div key={index} className="my-4">
                <CodeBlock code={item.value} language={item.language} />
              </div>
            );

          case 'list':
            return (
              <ul key={index} className="space-y-2 ml-6">
                {item.items.map((listItem, listIndex) => (
                  <li
                    key={listIndex}
                    className="text-slate-700 leading-relaxed list-disc"
                  >
                    {listItem}
                  </li>
                ))}
              </ul>
            );

          case 'table':
            return (
              <div key={index} className="overflow-x-auto my-4">
                <table className="min-w-full divide-y divide-slate-200 border border-slate-200 rounded-lg overflow-hidden">
                  <thead className="bg-slate-100">
                    <tr>
                      {item.headers.map((header, headerIndex) => (
                        <th
                          key={headerIndex}
                          className="px-6 py-3 text-left text-xs font-semibold text-slate-700 uppercase tracking-wider"
                        >
                          {header}
                        </th>
                      ))}
                    </tr>
                  </thead>
                  <tbody className="bg-white divide-y divide-slate-200">
                    {item.rows.map((row, rowIndex) => (
                      <tr
                        key={rowIndex}
                        className={rowIndex % 2 === 0 ? 'bg-white' : 'bg-slate-50'}
                      >
                        {row.map((cell, cellIndex) => (
                          <td
                            key={cellIndex}
                            className="px-6 py-4 text-sm text-slate-700"
                          >
                            {cell}
                          </td>
                        ))}
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            );

          case 'image':
            return (
              <div key={index} className="my-6">
                <img
                  src={item.url}
                  alt={item.alt || 'Diagram'}
                  className="max-w-full h-auto rounded-lg border border-slate-200 shadow-sm"
                />
                {item.caption && (
                  <p className="text-center text-sm text-slate-500 mt-2 italic">
                    {item.caption}
                  </p>
                )}
              </div>
            );

          case 'heading':
            return (
              <h3
                key={index}
                className="text-xl font-bold text-slate-900 mt-6 mb-3 pb-2 border-b-2 border-indigo-500"
              >
                {item.value}
              </h3>
            );

          default:
            return null;
        }
      })}
    </div>
  );
};

export default ContentRenderer;

